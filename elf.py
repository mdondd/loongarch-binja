# Binary Ninja does not properly resolve relocations for LoongArch ELF binaries,
# so we need to implement this manually.

import struct

def relocate_elf(bv):
    all_relocations = []

    for section in bv.sections.values():
        if section.name.startswith(".rel"):
            relocations = parse_elf_relocations(bv, section.start, section.length, section.name)
            apply_relocations(bv, relocations)
            all_relocations.extend(relocations)

    bv.reanalyze()
    rename_plt_functions(bv, all_relocations)

def rename_plt_functions(bv, relocations):
    print("renaming PLT stubs")

    plt_section = bv.get_section_by_name('.plt')
    if not plt_section:
        print("No .plt section found")
        return

    plt_functions = []
    for func in bv.functions:
        if plt_section.start <= func.start < plt_section.start + plt_section.length:
            plt_functions.append(func)

    for func in plt_functions:
        for block in func.basic_blocks:
            addr = block.start
            while addr < block.end:
                refs = bv.get_code_refs_from(addr)
                #print("refs from: ", hex(addr))
                for ref_addr in refs:
                    #print(hex(ref_addr))
                    for reloc in relocations:
                        #print(reloc)
                        if "target_address" in reloc and ref_addr == reloc["target_address"]:
                            func.name = reloc["symbol_name"]
                            break
                addr += 4

def virtual_address_to_file_offset(bv, virtual_addr):
    for section in bv.sections.values():
        if section.start <= virtual_addr < section.start + section.length:
            offset_within_section = virtual_addr - section.start
            file_offset = (section.start - bv.start) + offset_within_section
            return file_offset
    return None

def parse_elf_relocations(bv, section_addr, section_size, section_name=""):
    endian = '<'

    is_rela = '.rela' in section_name.lower() if section_name else False

    rel_entry_size = 16
    rela_entry_size = 24

    if not section_name:
        if section_size % rela_entry_size == 0:
            is_rela = True
            entry_size = rela_entry_size
        elif section_size % rel_entry_size == 0:
            is_rela = False
            entry_size = rel_entry_size
        else:
            print("Warning: Cannot determine relocation type, assuming REL")
            is_rela = False
            entry_size = rel_entry_size
    else:
        entry_size = rela_entry_size if is_rela else rel_entry_size

    num_entries = section_size // entry_size
    relocations = []

    print(f"\nParsing {num_entries} {'RELA' if is_rela else 'REL'} entries from 0x{section_addr:x}")
    print(f"Entry size: {entry_size} bytes")
    print("-" * 80)

    for i in range(num_entries):
        entry_addr = section_addr + (i * entry_size)
        entry_data = bv.read(entry_addr, entry_size)

        if not entry_data or len(entry_data) < entry_size:
            print(f"Error reading entry {i} at 0x{entry_addr:x}")
            continue

        reloc = {}

        reloc['r_offset'] = struct.unpack(f'{endian}Q', entry_data[0:8])[0]
        reloc['r_info'] = struct.unpack(f'{endian}Q', entry_data[8:16])[0]

        reloc['r_sym'] = reloc['r_info'] >> 32
        reloc['r_type'] = reloc['r_info'] & 0xffffffff

        if is_rela:
            reloc['r_addend'] = struct.unpack(f'{endian}q', entry_data[16:24])[0]

        reloc['symbol_name'] = resolve_symbol_by_index(bv, reloc['r_sym'])

        reloc['type_name'] = "test" #get_reloc_type_name(bv, reloc['r_type'])

        relocations.append(reloc)

        print(f"[{i:4d}] Offset: 0x{reloc['r_offset']:08x}", end="")
        print(f"  Type: {reloc['type_name']:20s} ({reloc['r_type']:3d})", end="")
        print(f"  Symbol: [{reloc['r_sym']:4d}] {reloc['symbol_name'] or 'N/A':20s}", end="")
        if is_rela:
            print(f"  Addend: {reloc['r_addend']:+8d}", end="")
        print()

    return relocations

def apply_relocations(bv, relocations):
    applied_count = 0
    for reloc in relocations:
        symbol_address = get_symbol_address(bv, reloc['symbol_name'])
        if symbol_address is None:
            print(f"Warning: Could not resolve symbol '{reloc['symbol_name']}'")
            continue

        file_offset = reloc['r_offset']
        target_address = file_offset_to_virtual_address(bv, file_offset)
        if target_address is None:
            print(f"Warning: Could not map file offset 0x{file_offset:x} to virtual address")
            continue

        addend = reloc.get("r_addend", 0)
        final_address = symbol_address + addend

        reloc["target_address"] = target_address
        reloc["final_address"] = final_address

        try:
            address_bytes = struct.pack('<Q', final_address)
            bv.write(target_address, address_bytes)
            applied_count += 1
            print(f"Applied relocation at 0x{target_address:x} (file offset 0x{file_offset:x}): {reloc['symbol_name']} -> 0x{final_address:x}")
        except Exception as e:
            print(f"Error applying relocation at 0x{target_address:x}: {e}")

    print(f"Applied {applied_count} relocations")

def get_symbol_address(bv, symbol_name):
    if not symbol_name:
        return None

    for symbol in bv.get_symbols():
        if symbol.name == symbol_name:
            return symbol.address

    return None

def file_offset_to_virtual_address(bv, file_offset):
    for section in bv.sections.values():
        section_file_start = section.start - bv.start # hmmmmmmmm
        section_file_end = section_file_start + section.length

        if section_file_start <= file_offset < section_file_end:
            offset_within_section = file_offset - section_file_start
            virtual_address = section.start + offset_within_section
            return virtual_address

    return None

def resolve_symbol_by_index(bv, sym_index):
    if sym_index == 0:
        return None

    symtab_section = bv.get_section_by_name(".symtab")
    dynsym_section = bv.get_section_by_name(".dynsym")

    symbol_table = symtab_section or dynsym_section
    if not symbol_table:
        return f"sym_{sym_index}"

    strtab_name = '.strtab' if symtab_section else '.dynstr'
    strtab_section = bv.get_section_by_name(strtab_name)
    if not strtab_section:
        return f"sym_{sym_index}"

    sym_entry_size = 24
    if sym_index * sym_entry_size >= symbol_table.length:
        return f"sym_{sym_index}"

    sym_offset = symbol_table.start + (sym_index * sym_entry_size)
    sym_data = bv.read(sym_offset, sym_entry_size)

    if not sym_data or len(sym_data) < sym_entry_size:
        return f"sym_{sym_index}"

    st_name = struct.unpack('<I', sym_data[0:4])[0]

    if st_name == 0:
        return None

    if st_name >= strtab_section.length:
        return f"sym_{sym_index}"

    string_offset = strtab_section.start + st_name
    string_data = bv.read(string_offset, 256)

    if not string_data:
        return f"sym_{sym_index}"

    null_pos = string_data.find(b'\x00')
    if null_pos == -1:
        symbol_name = string_data.decode('utf-8', errors='replace')
    else:
        symbol_name = string_data[:null_pos].decode('utf-8', errors='replace')

    return symbol_name if symbol_name else f"sym_{sym_index}"