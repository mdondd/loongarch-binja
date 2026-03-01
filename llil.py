from binaryninja import Architecture, LowLevelILFunction, LowLevelILLabel

from loongarch.isa import Opcode
from loongarch.util import get_gp_reg_name, get_lsx_reg_name, sign_extend


def get_il(decoded, addr: int, il: LowLevelILFunction):
    with open("/tmp/dbg", "a+") as f:
        f.write(hex(addr)+"\n")

    def get_reg_il(reg_num, size=8):
        if reg_num == 0:
            return il.const(size, 0)
        reg_name = get_gp_reg_name(reg_num)
        return il.reg(size, reg_name)

    def emit_load(size):
        rj = get_reg_il(operands[1][1], 8)
        imm = il.const(8, sign_extend(operands[2][1], 12))
        ld_addr = il.add(8, rj, imm)
        if size <= 8:
            if operands[0][1] == 0:
                il.append(il.nop())
            else:
                il.append(
                    il.set_reg(
                        8,
                        get_gp_reg_name(operands[0][1]),
                        il.sign_extend(8, il.load(size, ld_addr)),
                    )
                )
        elif size == 16:
            il.append(
                il.set_reg(16, get_lsx_reg_name(operands[0][1]), il.load(size, ld_addr))
            )

    def emit_load_zext(size):
        rj = get_reg_il(operands[1][1], 8)
        imm = il.const(8, sign_extend(operands[2][1], 12))
        ld_addr = il.add(8, rj, imm)
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            il.append(
                il.set_reg(
                    8,
                    get_gp_reg_name(operands[0][1]),
                    il.zero_extend(8, il.load(size, ld_addr)),
                )
            )

    def emit_store(size):
        rj = get_reg_il(operands[1][1], 8)
        imm = il.const(8, sign_extend(operands[2][1], 12))
        st_addr = il.add(8, rj, imm)
        if size <= 8:
            il.append(
                il.store(size, st_addr, il.reg(8, get_gp_reg_name(operands[0][1])))
            )
        elif size == 16:
            il.append(
                il.store(size, st_addr, il.reg(16, get_lsx_reg_name(operands[0][1])))
            )

    def emit_loadx(size, zext=False):
        rj = get_reg_il(operands[1][1], 8)
        rk = get_reg_il(operands[2][1], 8)
        ld_addr = il.add(8, rj, rk)
        if zext:
            tmp = il.zero_extend(8, il.load(size, ld_addr))
        else:
            tmp = il.sign_extend(8, il.load(size, ld_addr))
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), tmp))

    def emit_storex(size):
        rj = get_reg_il(operands[1][1], 8)
        rk = get_reg_il(operands[2][1], 8)
        st_addr = il.add(8, rj, rk)
        il.append(il.store(size, st_addr, il.reg(8, get_gp_reg_name(operands[0][1]))))

    def emit_conditional_jmp(cond, imm_op, imm_bits=16):
        # True dst
        true_dest_addr = il.const(8, addr + sign_extend(imm_op << 2, imm_bits + 2))

        true_dest = il.get_label_for_address(
            Architecture["LoongArch64"], addr + sign_extend(imm_op << 2, imm_bits + 2)
        )
        if true_dest is None:
            true_dest = LowLevelILLabel()
            indirect = True
        else:
            indirect = False

        # print("true_dest", true_dest)

        # False dst
        false_dest = il.get_label_for_address(Architecture["LoongArch64"], addr + 4)
        false_dest_exists = True
        if false_dest is None:
            false_dest = LowLevelILLabel()
            false_dest_exists = False

        # print("false_dest", false_dest)
        # print("false_dest_exists", false_dest_exists)

        il.append(il.if_expr(cond, true_dest, false_dest))

        if indirect:
            il.mark_label(true_dest)
            il.append(il.jump(true_dest_addr))

        if not false_dest_exists:
            il.mark_label(false_dest)

    opcode = decoded.instruction_def.opcode_enum
    operands = decoded.operands

    # il.append(il.unimplemented())
    # return

    # print(opcode)

    # il.append(il.nop())
    # return

    #
    # Arithmetic Instructions
    #

    if opcode == Opcode.ADD_W:
        rj = get_reg_il(operands[1][1], 4)
        rk = get_reg_il(operands[2][1], 4)
        result = il.add(4, rj, rk)
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            il.append(il.set_reg(4, get_gp_reg_name(operands[0][1]), result))

    elif opcode == Opcode.ADD_D:
        rj = get_reg_il(operands[1][1], 8)
        rk = get_reg_il(operands[2][1], 8)
        result = il.add(8, rj, rk)
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), result))

    elif opcode == Opcode.SUB_W:
        rj = get_reg_il(operands[1][1], 4)
        rk = get_reg_il(operands[2][1], 4)
        result = il.sub(4, rj, rk)
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            il.append(il.set_reg(4, get_gp_reg_name(operands[0][1]), result))

    elif opcode == Opcode.SUB_D:
        rj = get_reg_il(operands[1][1], 8)
        rk = get_reg_il(operands[2][1], 8)
        result = il.sub(8, rj, rk)
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), result))

    elif opcode == Opcode.ADDI_W:
        rj = get_reg_il(operands[1][1], 4)
        imm = il.const(4, sign_extend(operands[2][1], 12))
        result = il.add(4, rj, imm)
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            il.append(il.set_reg(4, get_gp_reg_name(operands[0][1]), result))

    elif opcode == Opcode.ADDI_D:
        rj = get_reg_il(operands[1][1], 8)
        imm = il.const(8, sign_extend(operands[2][1], 12))
        result = il.add(8, rj, imm)
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), result))

    elif opcode == Opcode.AND:
        rj = get_reg_il(operands[1][1], 8)
        rk = get_reg_il(operands[2][1], 8)
        result = il.and_expr(8, rj, rk)
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), result))

    elif opcode == Opcode.OR:
        rj = get_reg_il(operands[1][1], 8)
        rk = get_reg_il(operands[2][1], 8)
        result = il.or_expr(8, rj, rk)
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), result))

    elif opcode == Opcode.NOR:
        rj = get_reg_il(operands[1][1], 8)
        rk = get_reg_il(operands[2][1], 8)
        result = il.not_expr(8, il.or_expr(8, rj, rk))
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), result))

    elif opcode == Opcode.XOR:
        rj = get_reg_il(operands[1][1], 8)
        rk = get_reg_il(operands[2][1], 8)
        result = il.xor_expr(8, rj, rk)
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), result))

    elif opcode == Opcode.ANDN:
        rj = get_reg_il(operands[1][1], 8)
        rk = il.not_expr(8, get_reg_il(operands[2][1], 8))
        result = il.and_expr(8, rj, rk)
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), result))

    elif opcode == Opcode.ORN:
        rj = get_reg_il(operands[1][1], 8)
        rk = il.not_expr(8, get_reg_il(operands[2][1], 8))
        result = il.or_expr(8, rj, rk)
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), result))

    elif opcode == Opcode.ANDI:
        rj = get_reg_il(operands[1][1], 8)
        imm = il.const(8, operands[2][1])
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            result = il.and_expr(8, rj, imm)
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), result))

    elif opcode == Opcode.ORI:
        rj = get_reg_il(operands[1][1], 8)
        imm = il.const(8, operands[2][1])
        result = il.or_expr(8, rj, imm)
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), result))

    elif opcode == Opcode.XORI:
        rj = get_reg_il(operands[1][1], 8)
        imm = il.const(8, operands[2][1])
        result = il.xor_expr(8, rj, imm)
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), result))

    elif opcode == Opcode.ALSL_W:
        rj = get_reg_il(operands[1][1], 4)
        rk = get_reg_il(operands[2][1], 4)
        sa = operands[3][1]
        shifted = il.shift_left(4, rj, il.const(4, sa))
        result = il.sign_extend(8, il.add(8, shifted, rk))
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), result))

    elif opcode == Opcode.ALSL_WU:
        rj = get_reg_il(operands[1][1], 4)
        rk = get_reg_il(operands[2][1], 4)
        sa = operands[3][1]
        shifted = il.shift_left(4, rj, il.const(4, sa))
        result = il.zero_extend(8, il.add(8, shifted, rk))
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), result))

    elif opcode == Opcode.ALSL_D:
        rj = get_reg_il(operands[1][1], 8)
        rk = get_reg_il(operands[2][1], 8)
        sa = operands[3][1]
        shifted = il.shift_left(8, rj, il.const(8, sa))
        result = il.add(8, shifted, rk)
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), result))

    elif opcode == Opcode.MUL_W:
        rj = get_reg_il(operands[1][1], 4)
        rk = get_reg_il(operands[2][1], 4)
        result = il.mult(4, rj, rk)
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            il.append(il.set_reg(4, get_gp_reg_name(operands[0][1]), result))

    elif opcode == Opcode.MULH_W:
        rj = get_reg_il(operands[1][1], 4)
        rk = get_reg_il(operands[2][1], 4)
        product = il.mult_double_prec_signed(8, rj, rk)
        high_part = il.logical_shift_right(8, product, il.const(1, 32))
        result = il.sign_extend(8, il.low_part(4, high_part))
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), result))

    elif opcode == Opcode.MULH_WU:
        rj = get_reg_il(operands[1][1], 4)
        rk = get_reg_il(operands[2][1], 4)
        product = il.mult_double_prec_unsigned(8, rj, rk)
        high_part = il.logical_shift_right(8, product, il.const(1, 32))
        result = il.sign_extend(8, il.low_part(4, high_part))
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), result))

    elif opcode == Opcode.MUL_D:
        rj = get_reg_il(operands[1][1], 8)
        rk = get_reg_il(operands[2][1], 8)
        result = il.mult(8, rj, rk)
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), result))

    elif opcode == Opcode.MULH_D:
        rj = get_reg_il(operands[1][1], 8)
        rk = get_reg_il(operands[2][1], 8)
        product = il.mult_double_prec_signed(16, rj, rk)
        high_part = il.logical_shift_right(16, product, il.const(1, 64))
        result = il.low_part(8, high_part)
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), result))

    elif opcode == Opcode.MULH_DU:
        rj = get_reg_il(operands[1][1], 8)
        rk = get_reg_il(operands[2][1], 8)
        product = il.mult_double_prec_unsigned(16, rj, rk)
        high_part = il.logical_shift_right(16, product, il.const(1, 64))
        result = il.low_part(8, high_part)
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), result))

    elif opcode == Opcode.MULW_D_W:
        rj = get_reg_il(operands[1][1], 4)
        rk = get_reg_il(operands[2][1], 4)
        result = il.mult_double_prec_signed(8, rj, rk)
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), result))

    elif opcode == Opcode.MULW_D_WU:
        rj = get_reg_il(operands[1][1], 4)
        rk = get_reg_il(operands[2][1], 4)
        result = il.mult_double_prec_unsigned(8, rj, rk)
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), result))

    elif opcode == Opcode.DIV_W:
        rj = get_reg_il(operands[1][1], 4)
        rk = get_reg_il(operands[2][1], 4)
        result = il.sign_extend(8, il.div_signed(4, rj, rk))
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), result))

    elif opcode == Opcode.MOD_W:
        rj = get_reg_il(operands[1][1], 4)
        rk = get_reg_il(operands[2][1], 4)
        result = il.sign_extend(8, il.mod_signed(4, rj, rk))
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), result))

    elif opcode == Opcode.DIV_WU:
        rj = get_reg_il(operands[1][1], 4)
        rk = get_reg_il(operands[2][1], 4)
        result = il.sign_extend(8, il.div_unsigned(4, rj, rk))
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), result))

    elif opcode == Opcode.MOD_WU:
        rj = get_reg_il(operands[1][1], 4)
        rk = get_reg_il(operands[2][1], 4)
        result = il.sign_extend(8, il.mod_unsigned(4, rj, rk))
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), result))

    elif opcode == Opcode.DIV_D:
        rj = get_reg_il(operands[1][1], 8)
        rk = get_reg_il(operands[2][1], 8)
        result = il.div_signed(8, rj, rk)
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), result))

    elif opcode == Opcode.MOD_D:
        rj = get_reg_il(operands[1][1], 8)
        rk = get_reg_il(operands[2][1], 8)
        result = il.mod_signed(8, rj, rk)
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), result))

    elif opcode == Opcode.DIV_DU:
        rj = get_reg_il(operands[1][1], 8)
        rk = get_reg_il(operands[2][1], 8)
        result = il.div_unsigned(8, rj, rk)
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), result))

    elif opcode == Opcode.MOD_DU:
        rj = get_reg_il(operands[1][1], 8)
        rk = get_reg_il(operands[2][1], 8)
        result = il.mod_unsigned(8, rj, rk)
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), result))

    elif opcode == Opcode.SLL_W:
        rj = get_reg_il(operands[1][1], 4)
        rk = il.and_expr(1, get_reg_il(operands[2][1], 1), il.const(1, 0x1F))
        shifted = il.shift_left(4, rj, rk)
        result = il.sign_extend(8, shifted)
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), result))

    elif opcode == Opcode.SRL_W:
        rj = get_reg_il(operands[1][1], 4)
        rk = il.and_expr(1, get_reg_il(operands[2][1], 1), il.const(1, 0x1F))
        shifted = il.logical_shift_right(4, rj, rk)
        result = il.sign_extend(8, shifted)
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), result))

    elif opcode == Opcode.SRA_W:
        rj = get_reg_il(operands[1][1], 4)
        rk = il.and_expr(1, get_reg_il(operands[2][1], 1), il.const(1, 0x1F))
        shifted = il.arith_shift_right(4, rj, rk)
        result = il.sign_extend(8, shifted)
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), result))

    elif opcode == Opcode.ROTR_W:
        rj = get_reg_il(operands[1][1], 4)
        rk = il.and_expr(1, get_reg_il(operands[2][1], 1), il.const(1, 0x1F))
        rotated = il.rotate_right(4, rj, rk)
        result = il.sign_extend(8, rotated)
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), result))

    elif opcode == Opcode.SLLI_W:
        rj = get_reg_il(operands[1][1], 4)
        shift_amount = il.const(1, operands[2][1] & 0x1F)
        shifted = il.shift_left(4, rj, shift_amount)
        result = il.sign_extend(8, shifted)
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), result))

    elif opcode == Opcode.SRLI_W:
        rj = get_reg_il(operands[1][1], 4)
        shift_amount = il.const(1, operands[2][1] & 0x1F)
        shifted = il.logical_shift_right(4, rj, shift_amount)
        result = il.sign_extend(8, shifted)
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), result))

    elif opcode == Opcode.SRAI_W:
        rj = get_reg_il(operands[1][1], 4)
        shift_amount = il.const(1, operands[2][1] & 0x1F)
        shifted = il.arith_shift_right(4, rj, shift_amount)
        result = il.sign_extend(8, shifted)
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), result))

    elif opcode == Opcode.ROTRI_W:
        rj = get_reg_il(operands[1][1], 4)
        shift_amount = il.const(1, operands[2][1] & 0x1F)
        rotated = il.rotate_right(4, rj, shift_amount)
        result = il.sign_extend(8, rotated)
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), result))

    elif opcode == Opcode.SLL_D:
        rj = get_reg_il(operands[1][1], 8)
        rk = il.and_expr(1, get_reg_il(operands[2][1], 1), il.const(1, 0x3F))
        result = il.shift_left(8, rj, rk)
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), result))

    elif opcode == Opcode.SRL_D:
        rj = get_reg_il(operands[1][1], 8)
        rk = il.and_expr(1, get_reg_il(operands[2][1], 1), il.const(1, 0x3F))
        result = il.logical_shift_right(8, rj, rk)
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), result))

    elif opcode == Opcode.SRA_D:
        rj = get_reg_il(operands[1][1], 8)
        rk = il.and_expr(1, get_reg_il(operands[2][1], 1), il.const(1, 0x3F))
        result = il.arith_shift_right(8, rj, rk)
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), result))

    elif opcode == Opcode.ROTR_D:
        rj = get_reg_il(operands[1][1], 8)
        rk = il.and_expr(1, get_reg_il(operands[2][1], 1), il.const(1, 0x3F))
        result = il.rotate_right(8, rj, rk)
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), result))

    elif opcode == Opcode.SLLI_D:
        rj = get_reg_il(operands[1][1], 8)
        shift_amount = il.const(8, operands[2][1] & 0x3F)
        result = il.shift_left(8, rj, shift_amount)
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), result))

    elif opcode == Opcode.SRLI_D:
        rj = get_reg_il(operands[1][1], 8)
        shift_amount = il.const(8, operands[2][1] & 0x3F)
        result = il.logical_shift_right(8, rj, shift_amount)
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), result))

    elif opcode == Opcode.SRAI_D:
        rj = get_reg_il(operands[1][1], 8)
        shift_amount = il.const(8, operands[2][1] & 0x3F)
        result = il.arith_shift_right(8, rj, shift_amount)
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), result))

    elif opcode == Opcode.ROTRI_D:
        rj = get_reg_il(operands[1][1], 8)
        shift_amount = il.const(8, operands[2][1] & 0x3F)
        result = il.rotate_right(8, rj, shift_amount)
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), result))

    elif opcode == Opcode.BSTRPICK_W:
        rj = get_reg_il(operands[1][1], 8)
        msbw = operands[3][1]
        lsbw = operands[2][1]

        # mask for the bit field [msbw:lsbw]
        width = msbw - lsbw + 1
        mask = il.const(4, (1 << width) - 1)
        shifted = il.logical_shift_right(4, il.low_part(4, rj), il.const(1, lsbw))
        extracted = il.and_expr(4, shifted, mask)

        result = il.sign_extend(8, extracted)

        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), result))

    elif opcode == Opcode.BSTRPICK_D:
        rj = get_reg_il(operands[1][1], 8)
        msbd = operands[3][1]
        lsbd = operands[2][1]

        # mask for the bit field [msbd:lsbd]
        width = msbd - lsbd + 1
        mask = il.const(8, (1 << width) - 1)
        shifted = il.logical_shift_right(8, rj, il.const(1, lsbd))
        extracted = il.and_expr(8, shifted, mask)
        result = extracted

        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), result))

    elif opcode == Opcode.EXT_W_B:
        rj = get_reg_il(operands[1][1], 1)
        result = il.sign_extend(8, rj)
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), result))

    elif opcode == Opcode.EXT_W_H:
        rj = get_reg_il(operands[1][1], 2)
        result = il.sign_extend(8, rj)
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), result))

    elif opcode == Opcode.MASKEQZ:
        rj = get_reg_il(operands[1][1], 8)
        rk = get_reg_il(operands[2][1], 8)
        zero = il.const(8, 0)
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            t = LowLevelILLabel()
            f = LowLevelILLabel()
            skip = LowLevelILLabel()
            condition = il.compare_equal(8, zero, rk)
            il.append(il.if_expr(condition, t, f))
            il.mark_label(t)
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), zero))
            il.append(il.goto(skip))
            il.mark_label(f)
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), rj))
            il.append(il.goto(skip))
            il.mark_label(skip)

    elif opcode == Opcode.MASKNEZ:
        rj = get_reg_il(operands[1][1], 8)
        rk = get_reg_il(operands[2][1], 8)
        zero = il.const(8, 0)
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            t = LowLevelILLabel()
            f = LowLevelILLabel()
            skip = LowLevelILLabel()
            condition = il.compare_not_equal(8, zero, rk)
            il.append(il.if_expr(condition, t, f))
            il.mark_label(t)
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), zero))
            il.append(il.goto(skip))
            il.mark_label(f)
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), rj))
            il.append(il.goto(skip))
            il.mark_label(skip)

    elif opcode == Opcode.SLT:
        rj = get_reg_il(operands[1][1], 8)
        rk = get_reg_il(operands[2][1], 8)
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            t = LowLevelILLabel()
            f = LowLevelILLabel()
            condition = il.compare_signed_less_than(8, rj, rk)
            il.append(il.if_expr(condition, t, f))
            il.mark_label(t)
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), il.const(8, 1)))
            skip = LowLevelILLabel()
            il.append(il.goto(skip))
            il.mark_label(f)
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), il.const(8, 0)))
            il.mark_label(skip)

    elif opcode == Opcode.SLTU:
        rj = get_reg_il(operands[1][1], 8)
        rk = get_reg_il(operands[2][1], 8)
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            t = LowLevelILLabel()
            f = LowLevelILLabel()
            condition = il.compare_unsigned_less_than(8, rj, rk)
            il.append(il.if_expr(condition, t, f))
            il.mark_label(t)
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), il.const(8, 1)))
            skip = LowLevelILLabel()
            il.append(il.goto(skip))
            il.mark_label(f)
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), il.const(8, 0)))
            il.mark_label(skip)

    elif opcode == Opcode.SLTI:
        rj = get_reg_il(operands[1][1], 8)
        imm = il.const(8, sign_extend(operands[2][1], 12))
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            t = LowLevelILLabel()
            f = LowLevelILLabel()
            condition = il.compare_signed_less_than(8, rj, imm)
            il.append(il.if_expr(condition, t, f))
            il.mark_label(t)
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), il.const(8, 1)))
            skip = LowLevelILLabel()
            il.append(il.goto(skip))
            il.mark_label(f)
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), il.const(8, 0)))
            il.mark_label(skip)

    elif opcode == Opcode.SLTUI:
        rj = get_reg_il(operands[1][1], 8)
        imm = il.const(8, sign_extend(operands[2][1], 12))
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            t = LowLevelILLabel()
            f = LowLevelILLabel()
            condition = il.compare_unsigned_less_than(8, rj, imm)
            il.append(il.if_expr(condition, t, f))
            il.mark_label(t)
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), il.const(8, 1)))
            skip = LowLevelILLabel()
            il.append(il.goto(skip))
            il.mark_label(f)
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), il.const(8, 0)))
            il.mark_label(skip)

    elif opcode == Opcode.LU12I_W:
        imm = il.const(8, sign_extend(operands[1][1] << 12, 32))
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), imm))

    elif opcode == Opcode.LU32I_D:
        rd = il.zero_extend(8, get_reg_il(operands[0][1], 4))
        imm = il.const(8, sign_extend(operands[1][1], 32))
        result = il.or_expr(8, il.shift_left(8, imm, il.const(1, 32)), rd)
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), result))

    elif opcode == Opcode.LU52I_D:
        rj = get_reg_il(operands[1][1], 8)
        imm = il.shift_left(8, il.const(8, operands[2][1]), il.const(1, 52))
        lower = il.and_expr(8, rj, il.const(8, 0x000FFFFFFFFFFFFF))
        result = il.or_expr(8, imm, lower)
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), result))

    #
    # PC-relative
    #

    elif opcode == Opcode.PCADDI:
        result = il.const(8, addr + sign_extend(operands[1][1] << 2, 22))
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), result))

    elif opcode == Opcode.PCADDU12I:
        result = il.const(8, addr + sign_extend(operands[1][1] << 12, 32))
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), result))

    elif opcode == Opcode.PCADDU18I:
        result = il.const(8, addr + sign_extend(operands[1][1] << 18, 36))
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), result))

    elif opcode == Opcode.PCALAU12I:
        result = il.const(
            8, (addr + sign_extend(operands[1][1] << 12, 32)) & 0xFFFFFFFFFFFFF000
        )
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            il.append(il.set_reg(8, get_gp_reg_name(operands[0][1]), result))

    #
    # Memory Instructions
    #

    elif opcode == Opcode.LD_B:
        emit_load(1)
    elif opcode == Opcode.LD_H:
        emit_load(2)
    elif opcode == Opcode.LD_W:
        emit_load(4)
    elif opcode == Opcode.LD_D:
        emit_load(8)
    elif opcode == Opcode.LDPTR_W:
        rj = get_reg_il(operands[1][1], 8)
        imm = il.const(8, sign_extend(operands[2][1] << 2, 16))
        ld_addr = il.add(8, rj, imm)
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            il.append(
                il.set_reg(
                    8,
                    get_gp_reg_name(operands[0][1]),
                    il.sign_extend(8, il.load(4, ld_addr)),
                )
            )
    elif opcode == Opcode.LDPTR_D:
        rj = get_reg_il(operands[1][1], 8)
        imm = il.const(8, sign_extend(operands[2][1] << 2, 16))
        ld_addr = il.add(8, rj, imm)
        if operands[0][1] == 0:
            il.append(il.nop())
        else:
            il.append(
                il.set_reg(8, get_gp_reg_name(operands[0][1]), il.load(8, ld_addr))
            )
    elif opcode == Opcode.LD_BU:
        emit_load_zext(1)
    elif opcode == Opcode.LD_HU:
        emit_load_zext(2)
    elif opcode == Opcode.LD_WU:
        emit_load_zext(4)
    elif opcode == Opcode.LDX_B:
        emit_loadx(1, True)
    elif opcode == Opcode.LDX_H:
        emit_loadx(2, True)
    elif opcode == Opcode.LDX_W:
        emit_loadx(4, True)
    elif opcode == Opcode.LDX_D:
        emit_loadx(8, True)
    elif opcode == Opcode.LDX_BU:
        emit_loadx(1)
    elif opcode == Opcode.LDX_HU:
        emit_loadx(2)
    elif opcode == Opcode.LDX_WU:
        emit_loadx(4)

    elif opcode == Opcode.ST_B:
        emit_store(1)
    elif opcode == Opcode.ST_H:
        emit_store(2)
    elif opcode == Opcode.ST_W:
        emit_store(4)
    elif opcode == Opcode.ST_D:
        emit_store(8)
    elif opcode == Opcode.STPTR_W:
        rj = get_reg_il(operands[1][1], 8)
        imm = il.const(8, sign_extend(operands[2][1] << 2, 16))
        st_addr = il.add(8, rj, imm)
        il.append(il.store(4, st_addr, il.reg(8, get_gp_reg_name(operands[0][1]))))
    elif opcode == Opcode.STPTR_D:
        rj = get_reg_il(operands[1][1], 8)
        imm = il.const(8, sign_extend(operands[2][1] << 2, 16))
        st_addr = il.add(8, rj, imm)
        il.append(il.store(8, st_addr, il.reg(8, get_gp_reg_name(operands[0][1]))))
    elif opcode == Opcode.STX_B:
        emit_storex(1)
    elif opcode == Opcode.STX_H:
        emit_storex(2)
    elif opcode == Opcode.STX_W:
        emit_storex(4)
    elif opcode == Opcode.STX_D:
        emit_storex(8)

    #
    # Control Flow
    #

    # Conditional jumps
    elif opcode == Opcode.BEQ:
        rd = get_reg_il(operands[0][1], 8)
        rj = get_reg_il(operands[1][1], 8)
        cond = il.compare_equal(8, rj, rd)
        emit_conditional_jmp(cond, operands[2][1])
    elif opcode == Opcode.BNE:
        rd = get_reg_il(operands[0][1], 8)
        rj = get_reg_il(operands[1][1], 8)
        cond = il.compare_not_equal(8, rj, rd)
        emit_conditional_jmp(cond, operands[2][1])
    elif opcode == Opcode.BLT:
        rd = get_reg_il(operands[0][1], 8)
        rj = get_reg_il(operands[1][1], 8)
        cond = il.compare_signed_less_than(8, rj, rd)
        emit_conditional_jmp(cond, operands[2][1])
    elif opcode == Opcode.BGE:
        rd = get_reg_il(operands[0][1], 8)
        rj = get_reg_il(operands[1][1], 8)
        cond = il.compare_signed_greater_equal(8, rj, rd)
        emit_conditional_jmp(cond, operands[2][1])
    elif opcode == Opcode.BLTU:
        rd = get_reg_il(operands[0][1], 8)
        rj = get_reg_il(operands[1][1], 8)
        cond = il.compare_unsigned_less_than(8, rj, rd)
        emit_conditional_jmp(cond, operands[2][1])
    elif opcode == Opcode.BGEU:
        rd = get_reg_il(operands[0][1], 8)
        rj = get_reg_il(operands[1][1], 8)
        cond = il.compare_unsigned_greater_equal(8, rj, rd)
        emit_conditional_jmp(cond, operands[2][1])
    elif opcode == Opcode.BEQZ:
        rj = get_reg_il(operands[0][1], 8)
        z = il.const(8, 0)
        cond = il.compare_equal(8, rj, z)
        emit_conditional_jmp(cond, operands[1][1], 21)
    elif opcode == Opcode.BNEZ:
        rj = get_reg_il(operands[0][1], 8)
        z = il.const(8, 0)
        cond = il.compare_not_equal(8, rj, z)
        emit_conditional_jmp(cond, operands[1][1], 21)

    # Unconditional jumps
    elif opcode == Opcode.B:
        imm = sign_extend(operands[0][1] << 2, 28)
        dest_addr = il.const(8, addr + imm)
        dest = il.get_label_for_address(Architecture["LoongArch64"], dest_addr)
        if dest is None:
            il.append(il.jump(dest_addr))
        else:
            il.append(il.goto(dest))

    elif opcode == Opcode.BL:
        il.append(il.set_reg(8, "ra", il.const(8, addr + 4)))

        imm = sign_extend(operands[0][1] << 2, 28)
        dest_addr = il.const(8, addr + imm)
        dest = il.get_label_for_address(Architecture["LoongArch64"], dest_addr)
        if dest is None:
            il.append(il.call(dest_addr))
        else:
            il.append(il.goto(dest))

    elif opcode == Opcode.JIRL:
        rj = get_reg_il(operands[1][1], 8)
        imm = il.const(8, sign_extend(operands[2][1] << 2, 16))
        dest_addr = il.add(8, rj, imm)

        if operands[0][1] != 0:
            il.append(
                il.set_reg(8, get_gp_reg_name(operands[0][1]), il.const(8, addr + 4))
            )

        if operands[0][1] == 0 and operands[1][1] == 1 and operands[2][1] == 0:
            il.append(il.ret(dest_addr))
        else:
            if operands[0][1] == 0:
                il.append(il.call(dest_addr))
            else:
                il.append(il.jump(dest_addr))

    #
    # LSX Instructions
    #
    elif opcode == Opcode.VLD:
        emit_load(16)

    elif opcode == Opcode.VST:
        emit_store(16)

    else:
        il.append(il.unimplemented())
