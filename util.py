def sign_extend(value, width):
    sign_bit = 1 << (width - 1)

    if value & sign_bit:
        return value - (1 << width)
    else:
        return value

def get_gp_reg_name(reg_num):
    if reg_num == 0:
        return "zero"
    elif reg_num == 1:
        return "ra"
    elif reg_num == 2:
        return "tp"
    elif reg_num == 3:
        return "sp"
    elif 4 <= reg_num <= 11:
        return f"a{reg_num - 4}"
    elif 12 <= reg_num <= 20:
        return f"t{reg_num - 12}"
    elif reg_num == 21:
        return "r21"
    elif reg_num == 22:
        return "fp"
    elif 23 <= reg_num <= 31:
        return f"s{reg_num - 23}"
    else:
        return f"r{reg_num}"
    
def get_lsx_reg_name(reg_num):
    return f"v{reg_num}"

def get_lasx_reg_name(reg_num):
    return f"x{reg_num}"