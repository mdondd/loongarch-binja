from binaryninja import (
    Architecture,
    RegisterInfo,
    InstructionInfo,
    InstructionTextToken,
    InstructionTextTokenType,
    BranchType,
    log_error,
    LowLevelILFunction,
)
import binaryninja

import loongarch.isa
import loongarch.elf
from loongarch.util import get_gp_reg_name, get_lsx_reg_name, sign_extend
from loongarch.isa import LoongArchISA, EncodingFormat, Opcode
from loongarch.llil import get_il

from .calling_convention import LP64DCallingConvention

class Loongson64Architecture(Architecture):
    isa = LoongArchISA()
    name = "LoongArch64"
    address_size = 8
    default_int_size = 8
    instr_alignment = 4
    max_instr_length = 4

    regs = {}

    for i in range(32):
        regs[f"r{i}"] = RegisterInfo(f"r{i}", 8)

    # General-Purpose regs
    regs.update(
        {
            "zero": RegisterInfo("zero", 8),  # Zero
            "ra": RegisterInfo("ra", 8),  # Return address
            "tp": RegisterInfo("tp", 8),  # Thread pointer
            "sp": RegisterInfo("sp", 8),  # Stack pointer
            "a0": RegisterInfo("a0", 8),  # Argument 0
            "a1": RegisterInfo("a1", 8),  # Argument 1
            "a2": RegisterInfo("a2", 8),  # Argument 2
            "a3": RegisterInfo("a3", 8),  # Argument 3
            "a4": RegisterInfo("a4", 8),  # Argument 4
            "a5": RegisterInfo("a5", 8),  # Argument 5
            "a6": RegisterInfo("a6", 8),  # Argument 6
            "a7": RegisterInfo("a7", 8),  # Argument 7
            "t0": RegisterInfo("t0", 8),  # Temporary 0
            "t1": RegisterInfo("t1", 8),  # Temporary 1
            "t2": RegisterInfo("t2", 8),  # Temporary 2
            "t3": RegisterInfo("t3", 8),  # Temporary 3
            "t4": RegisterInfo("t4", 8),  # Temporary 4
            "t5": RegisterInfo("t5", 8),  # Temporary 5
            "t6": RegisterInfo("t6", 8),  # Temporary 6
            "t7": RegisterInfo("t7", 8),  # Temporary 7
            "t8": RegisterInfo("t8", 8),  # Temporary 8
            "fp": RegisterInfo("fp", 8),  # Frame pointer
            "s0": RegisterInfo("s0", 8),  # Saved 0
            "s1": RegisterInfo("s1", 8),  # Saved 1
            "s2": RegisterInfo("s2", 8),  # Saved 2
            "s3": RegisterInfo("s3", 8),  # Saved 3
            "s4": RegisterInfo("s4", 8),  # Saved 4
            "s5": RegisterInfo("s5", 8),  # Saved 5
            "s6": RegisterInfo("s6", 8),  # Saved 6
            "s7": RegisterInfo("s7", 8),  # Saved 7
            "s8": RegisterInfo("s8", 8),  # Saved 8
        }
    )

    # LASX vector regs
    for i in range(32):
        regs[f"x{i}"] = RegisterInfo(f"x{i}", 32)
    
    # LSX vector regs
    for i in range(32):
        regs[f"v{i}"] = RegisterInfo(f"v{i}", 16, 0)

    # FGPRs
    regs.update(
        {
            "fa0": RegisterInfo("x0", 4, 0),
            "fa1": RegisterInfo("x1", 4, 0),
            "fa2": RegisterInfo("x2", 4, 0),
            "fa3": RegisterInfo("x3", 4, 0),
            "fa4": RegisterInfo("x4", 4, 0),
            "fa5": RegisterInfo("x5", 4, 0),
            "fa6": RegisterInfo("x6", 4, 0),
            "fa7": RegisterInfo("x7", 4, 0),
            
            "fv0": RegisterInfo("fa0", 0, 0),
            "fv1": RegisterInfo("fa1", 0, 0),

            "ft0": RegisterInfo("x8", 4, 0),
            "ft1": RegisterInfo("x9", 4, 0),
            "ft2": RegisterInfo("x10", 4, 0),
            "ft3": RegisterInfo("x11", 4, 0),
            "ft4": RegisterInfo("x12", 4, 0),
            "ft5": RegisterInfo("x13", 4, 0),
            "ft6": RegisterInfo("x14", 4, 0),
            "ft7": RegisterInfo("x15", 4, 0),
            "ft8": RegisterInfo("x16", 4, 0),
            "ft9": RegisterInfo("x17", 4, 0),
            "ft10": RegisterInfo("x18", 4, 0),
            "ft11": RegisterInfo("x19", 4, 0),
            "ft12": RegisterInfo("x20", 4, 0),
            "ft13": RegisterInfo("x21", 4, 0),
            "ft14": RegisterInfo("x22", 4, 0),
            "ft15": RegisterInfo("x23", 4, 0),
            "fs0": RegisterInfo("x24", 4, 0),
            "fs1": RegisterInfo("x25", 4, 0),
            "fs2": RegisterInfo("x26", 4, 0),
            "fs3": RegisterInfo("x27", 4, 0),
            "fs4": RegisterInfo("x28", 4, 0),
            "fs5": RegisterInfo("x29", 4, 0),
            "fs6": RegisterInfo("x30", 4, 0),
            "fs7": RegisterInfo("x31", 4, 0),
        }
    )

    regs.update(
        {
            "pc": RegisterInfo("pc", 8),
        }
    )

    stack_pointer = "sp"
    link_reg = "ra"

    def get_instruction_info(self, data, addr):
        decoded = self.isa.disassemble(int.from_bytes(data, "little"), addr)
        if decoded is None:
            return None

        result = InstructionInfo()
        result.length = 4

        if decoded.instruction_def.name == "jirl":
            #if addr == 0x401e78:
            #    print(hex(addr), decoded.operands)
            #    print(decoded.operands)

            # Function return, if: rd = 0, rj = 1 (ra) and offset = 0
            if (
                decoded.operands[0][1] == 0 # zero
                and decoded.operands[1][1] == 1 # ra
                and decoded.operands[2][1] == 0 # imm = 0
            ):
                result.add_branch(BranchType.FunctionReturn)
            else:
                result.add_branch(BranchType.UnresolvedBranch)

        elif decoded.instruction_def.opcode_enum == Opcode.B:
            operand_value = decoded.operands[0][1]
            offs_width = decoded.operands[0][2]
            value = addr + sign_extend(operand_value << 2, offs_width + 2)

            result.add_branch(BranchType.UnconditionalBranch, value)

        elif decoded.instruction_def.opcode_enum == Opcode.BL:
            operand_value = decoded.operands[0][1]
            offs_width = decoded.operands[0][2]
            value = addr + sign_extend(operand_value << 2, offs_width + 2)

            result.add_branch(BranchType.CallDestination, value)

        elif decoded.instruction_def.opcode_enum in [
            Opcode.BEQZ,
            Opcode.BNEZ,
            Opcode.BCEQZ,
            Opcode.BCNEZ,
            Opcode.BEQ,
            Opcode.BNE,
            Opcode.BLT,
            Opcode.BGE,
            Opcode.BLTU,
            Opcode.BGEU,
        ]:
            value = None

            for op in decoded.operands:
                operand_type = op[0]
                
                if operand_type == "offs":
                    operand_value = op[1]
                    offs_width = op[2]
                    value = addr + sign_extend(operand_value << 2, offs_width + 2)

            assert value is not None

            result.add_branch(BranchType.TrueBranch, value)
            result.add_branch(BranchType.FalseBranch, addr + 4)

        return result

    def get_instruction_text(self, data, addr):
        tokens = []
        decoded = self.isa.disassemble(int.from_bytes(data, "little"), addr)
        if decoded is None:
            return None
        
        # Handle special cases
        if decoded.instruction_def.opcode_enum is Opcode.JIRL:
            if (
                decoded.operands[0][1] == 0 # zero
                and decoded.operands[1][1] == 1 # ra
                and decoded.operands[2][1] == 0 # imm = 0
            ):
                return [InstructionTextToken(
                        InstructionTextTokenType.InstructionToken, "ret"
                        )], 4

        # All other cases
        tokens.append(
            InstructionTextToken(
                InstructionTextTokenType.InstructionToken, decoded.instruction_def.name
            )
        )

        if decoded.instruction_def.format != EncodingFormat.EMPTY:
            tokens.append(InstructionTextToken(InstructionTextTokenType.TextToken, " "))
        else:
            return tokens, 4

        is_mem = decoded.instruction_def.opcode_enum in loongarch.isa.memory_instructions

        mem_finished = True

        for i, op in enumerate(decoded.operands):
            operand_type = op[0]
            operand_value = op[1]

            if is_mem:
                if operand_type == "rd":
                    tokens.append(
                        InstructionTextToken(
                            InstructionTextTokenType.RegisterToken,
                            get_gp_reg_name(operand_value),
                        )
                    )
                
                if operand_type == "vd":
                    tokens.append(
                        InstructionTextToken(
                            InstructionTextTokenType.RegisterToken,
                            get_lsx_reg_name(operand_value),
                        )
                    )

                # Address: [rj + imm]
                if operand_type == "rj":
                    mem_finished = False

                    tokens.append(
                        InstructionTextToken(
                            InstructionTextTokenType.BeginMemoryOperandToken, "["
                        )
                    )
                    tokens.append(
                        InstructionTextToken(
                            InstructionTextTokenType.RegisterToken,
                            get_gp_reg_name(operand_value),
                        )
                    )
                    tokens.append(
                        InstructionTextToken(InstructionTextTokenType.TextToken, "+")
                    )
                if operand_type == "imm":
                    if operand_value == 0:
                        txt = "0"
                    elif abs(operand_value) >= 16:
                        txt = "0x%x" % operand_value
                    else:
                        txt = "%d" % operand_value

                    tokens.append(
                        InstructionTextToken(
                            InstructionTextTokenType.IntegerToken, txt, operand_value
                        )
                    )
                    tokens.append(
                        InstructionTextToken(
                            InstructionTextTokenType.EndMemoryOperandToken, "]"
                        )
                    )
                    mem_finished = True

            # not a memory access instruction
            else:
                if operand_type in ["rj", "rk", "rd"]:
                    tokens.append(
                        InstructionTextToken(
                            InstructionTextTokenType.RegisterToken,
                            get_gp_reg_name(operand_value),
                        )
                    )

                elif operand_type in ["fa", "fj", "fk", "fd"]:
                    tokens.append(
                        InstructionTextToken(
                            InstructionTextTokenType.RegisterToken,
                            "f" + str(operand_value),
                        )
                    )

                elif operand_type in ["cj", "cd", "ca"]:
                    tokens.append(
                        InstructionTextToken(
                            InstructionTextTokenType.RegisterToken,
                            "c" + str(operand_value),
                        )
                    )

                elif operand_type in ["fcsrd", "fcsrd"]:
                    tokens.append(
                        InstructionTextToken(
                            InstructionTextTokenType.RegisterToken,
                            "fcsr" + str(operand_value),
                        )
                    )

                elif operand_type in ["offs"]:
                    offs_width = op[2]
                    value = addr + sign_extend(operand_value << 2, offs_width + 2)
                    txt = "0x%04x" % value
                    tokens.append(
                        InstructionTextToken(
                            InstructionTextTokenType.PossibleAddressToken, txt, value
                        )
                    )

                elif operand_type == "imm" and decoded.instruction_def.name in ["pcaddi", "pcaddu12i", "pcaddu18i"]:
                    offs_width = 20
                    value = addr + sign_extend(operand_value << 2, offs_width + 2)
                    txt = "0x%04x" % value
                    tokens.append(
                        InstructionTextToken(
                            InstructionTextTokenType.PossibleAddressToken, txt, value
                        )
                    )
                
                elif operand_type == "imm" and decoded.instruction_def.name == "pcalau12i":
                    offs_width = 20
                    value = (addr + sign_extend(operand_value << 2, offs_width + 2)) & 0xFFFFFFFFFFFFF000
                    txt = "0x%04x" % value
                    tokens.append(
                        InstructionTextToken(
                            InstructionTextTokenType.PossibleAddressToken, txt, value
                        )
                    )

                elif operand_type == "imm" and decoded.instruction_def.name not in ["pcaddi", "pcaddu12i", "pcaddu18i", "pcalau12i"]:
                    if operand_value == 0:
                        txt = "0"
                    elif abs(operand_value) >= 16:
                        txt = "0x%x" % operand_value
                    else:
                        txt = "%d" % operand_value

                    tokens.append(
                        InstructionTextToken(
                            InstructionTextTokenType.IntegerToken, txt, operand_value
                        )
                    )

                elif operand_type in ["ls", "ms"]:
                    tokens.append(
                        InstructionTextToken(
                            InstructionTextTokenType.IntegerToken, str(operand_value), operand_value
                        )
                    )

            if i < len(decoded.operands) - 1 and mem_finished:
                tokens.append(
                    InstructionTextToken(
                        InstructionTextTokenType.OperandSeparatorToken, ","
                    )
                )

        return tokens, 4

    def get_instruction_low_level_il(self, data, addr: int, il: LowLevelILFunction):
        #return None

        decoded = self.isa.disassemble(int.from_bytes(data, "little"), addr)
        if decoded is None:
            return None

        get_il(decoded, addr, il)

        return 4

Loongson64Architecture.register()

binaryninja.BinaryViewType["ELF"].register_arch(
    0x102,
    binaryninja.enums.Endianness.LittleEndian,
    binaryninja.Architecture["LoongArch64"],
)
binaryninja.BinaryViewType["PE"].register_arch(
    0x6264,
    binaryninja.enums.Endianness.LittleEndian,
    binaryninja.Architecture["LoongArch64"],
)

loongarch64 = binaryninja.architecture.Architecture["LoongArch64"]
loongarch64 = binaryninja.architecture.Architecture["LoongArch64"]
loongarch64.register_calling_convention(LP64DCallingConvention(loongarch64, "default"))
loongarch64.standalone_platform.default_calling_convention = loongarch64.calling_conventions["default"]

def relocate_elf_callback(bv):
    print("Relocating LoongArch ELF")
    loongarch.elf.relocate_elf(bv)

binaryninja.BinaryViewType["ELF"].add_binaryview_initial_analysis_completion_event(relocate_elf_callback)