from typing import Dict, List, Optional, Set
from dataclasses import dataclass
from enum import Enum, auto
import random

@dataclass
class Operands:
    ca: int = 0
    cd: int = 0
    cj: int = 0
    cop: int = 0
    csr: int = 0
    fa: int = 0
    fcond: int = 0
    fcsrd: int = 0
    fcsrs: int = 0
    fd: int = 0
    fj: int = 0
    fk: int = 0
    hint: int = 0
    imm: int = 0
    imm2: int = 0
    ls: int = 0
    ms: int = 0
    offs: int = 0
    offs_h: int = 0
    offs_l: int = 0
    rd: int = 0
    rj: int = 0
    rk: int = 0
    sa: int = 0
    va: int = 0
    vd: int = 0
    vj: int = 0
    vk: int = 0

class Opcode(Enum):
    ADD_W = auto()
    ADD_D = auto()
    SUB_W = auto()
    SUB_D = auto()
    SLT = auto()
    SLTU = auto()
    SLTI = auto()
    SLTUI = auto()
    NOR = auto()
    AND = auto()
    OR = auto()
    XOR = auto()
    ORN = auto()
    ANDN = auto()
    MUL_W = auto()
    MULH_W = auto()
    MULH_WU = auto()
    MUL_D = auto()
    MULH_D = auto()
    MULH_DU = auto()
    MULW_D_W = auto()
    MULW_D_WU = auto()
    DIV_W = auto()
    MOD_W = auto()
    DIV_WU = auto()
    MOD_WU = auto()
    DIV_D = auto()
    MOD_D = auto()
    DIV_DU = auto()
    MOD_DU = auto()
    ALSL_W = auto()
    ALSL_WU = auto()
    ALSL_D = auto()
    LU12I_W = auto()
    LU32I_D = auto()
    LU52I_D = auto()
    PCADDI = auto()
    PCALAU12I = auto()
    PCADDU12I = auto()
    PCADDU18I = auto()
    ADDI_W = auto()
    ADDI_D = auto()
    ADDU16I_D = auto()
    ANDI = auto()
    ORI = auto()
    XORI = auto()
    SLL_W = auto()
    SRL_W = auto()
    SRA_W = auto()
    SLL_D = auto()
    SRL_D = auto()
    SRA_D = auto()
    ROTR_W = auto()
    ROTR_D = auto()
    SLLI_W = auto()
    SLLI_D = auto()
    SRLI_W = auto()
    SRLI_D = auto()
    SRAI_W = auto()
    SRAI_D = auto()
    ROTRI_W = auto()
    ROTRI_D = auto()
    EXT_W_H = auto()
    EXT_W_B = auto()
    CLO_W = auto()
    CLZ_W = auto()
    CTO_W = auto()
    CTZ_W = auto()
    CLO_D = auto()
    CLZ_D = auto()
    CTO_D = auto()
    CTZ_D = auto()
    REVB_2H = auto()
    REVB_4H = auto()
    REVB_2W = auto()
    REVB_D = auto()
    REVH_2W = auto()
    REVH_D = auto()
    BITREV_4B = auto()
    BITREV_8B = auto()
    BITREV_W = auto()
    BITREV_D = auto()
    BYTEPICK_W = auto()
    BYTEPICK_D = auto()
    MASKEQZ = auto()
    MASKNEZ = auto()
    BSTRINS_W = auto()
    BSTRPICK_W = auto()
    BSTRINS_D = auto()
    BSTRPICK_D = auto()
    LD_B = auto()
    LD_H = auto()
    LD_W = auto()
    LD_D = auto()
    ST_B = auto()
    ST_H = auto()
    ST_W = auto()
    ST_D = auto()
    LD_BU = auto()
    LD_HU = auto()
    LD_WU = auto()
    LDX_B = auto()
    LDX_H = auto()
    LDX_W = auto()
    LDX_D = auto()
    STX_B = auto()
    STX_H = auto()
    STX_W = auto()
    STX_D = auto()
    LDX_BU = auto()
    LDX_HU = auto()
    LDX_WU = auto()
    PRELD = auto()
    PRELDX = auto()
    DBAR = auto()
    IBAR = auto()
    LDPTR_W = auto()
    STPTR_W = auto()
    LDPTR_D = auto()
    STPTR_D = auto()
    LDGT_B = auto()
    LDGT_H = auto()
    LDGT_W = auto()
    LDGT_D = auto()
    LDLE_B = auto()
    LDLE_H = auto()
    LDLE_W = auto()
    LDLE_D = auto()
    STGT_B = auto()
    STGT_H = auto()
    STGT_W = auto()
    STGT_D = auto()
    STLE_B = auto()
    STLE_H = auto()
    STLE_W = auto()
    STLE_D = auto()
    LL_W = auto()
    SC_W = auto()
    LL_D = auto()
    SC_D = auto()
    AMSWAP_W = auto()
    AMSWAP_D = auto()
    AMADD_W = auto()
    AMADD_D = auto()
    AMAND_W = auto()
    AMAND_D = auto()
    AMOR_W = auto()
    AMOR_D = auto()
    AMXOR_W = auto()
    AMXOR_D = auto()
    AMMAX_W = auto()
    AMMAX_D = auto()
    AMMIN_W = auto()
    AMMIN_D = auto()
    AMMAX_WU = auto()
    AMMAX_DU = auto()
    AMMIN_WU = auto()
    AMMIN_DU = auto()
    AMSWAP_DB_W = auto()
    AMSWAP_DB_D = auto()
    AMADD_DB_W = auto()
    AMADD_DB_D = auto()
    AMAND_DB_W = auto()
    AMAND_DB_D = auto()
    AMOR_DB_W = auto()
    AMOR_DB_D = auto()
    AMXOR_DB_W = auto()
    AMXOR_DB_D = auto()
    AMMAX_DB_W = auto()
    AMMAX_DB_D = auto()
    AMMIN_DB_W = auto()
    AMMIN_DB_D = auto()
    AMMAX_DB_WU = auto()
    AMMAX_DB_DU = auto()
    AMMIN_DB_WU = auto()
    AMMIN_DB_DU = auto()
    CRC_W_B_W = auto()
    CRC_W_H_W = auto()
    CRC_W_W_W = auto()
    CRC_W_D_W = auto()
    CRCC_W_B_W = auto()
    CRCC_W_H_W = auto()
    CRCC_W_W_W = auto()
    CRCC_W_D_W = auto()
    BREAK = auto()
    SYSCALL = auto()
    ASRTLE_D = auto()
    ASRTGT_D = auto()
    RDTIMEL_W = auto()
    RDTIMEH_W = auto()
    RDTIME_D = auto()
    CPUCFG = auto()
    FADD_S = auto()
    FADD_D = auto()
    FSUB_S = auto()
    FSUB_D = auto()
    FMUL_S = auto()
    FMUL_D = auto()
    FDIV_S = auto()
    FDIV_D = auto()
    FMADD_S = auto()
    FMADD_D = auto()
    FMSUB_S = auto()
    FMSUB_D = auto()
    FNMADD_S = auto()
    FNMADD_D = auto()
    FNMSUB_S = auto()
    FNMSUB_D = auto()
    FMAX_S = auto()
    FMAX_D = auto()
    FMIN_S = auto()
    FMIN_D = auto()
    FMAXA_S = auto()
    FMAXA_D = auto()
    FMINA_S = auto()
    FMINA_D = auto()
    FABS_S = auto()
    FABS_D = auto()
    FNEG_S = auto()
    FNEG_D = auto()
    FSQRT_S = auto()
    FSQRT_D = auto()
    FRECIP_S = auto()
    FRECIP_D = auto()
    FRSQRT_S = auto()
    FRSQRT_D = auto()
    FSCALEB_S = auto()
    FSCALEB_D = auto()
    FLOGB_S = auto()
    FLOGB_D = auto()
    FCOPYSIGN_S = auto()
    FCOPYSIGN_D = auto()
    FCLASS_S = auto()
    FCLASS_D = auto()
    FCMP_COND_S = auto()
    FCMP_COND_D = auto()
    FCVT_S_D = auto()
    FCVT_D_S = auto()
    FTINTRM_W_S = auto()
    FTINTRM_W_D = auto()
    FTINTRM_L_S = auto()
    FTINTRM_L_D = auto()
    FTINTRP_W_S = auto()
    FTINTRP_W_D = auto()
    FTINTRP_L_S = auto()
    FTINTRP_L_D = auto()
    FTINTRZ_W_S = auto()
    FTINTRZ_W_D = auto()
    FTINTRZ_L_S = auto()
    FTINTRZ_L_D = auto()
    FTINTRNE_W_S = auto()
    FTINTRNE_W_D = auto()
    FTINTRNE_L_S = auto()
    FTINTRNE_L_D = auto()
    FTINT_W_S = auto()
    FTINT_W_D = auto()
    FTINT_L_S = auto()
    FTINT_L_D = auto()
    FFINT_S_W = auto()
    FFINT_S_L = auto()
    FFINT_D_W = auto()
    FFINT_D_L = auto()
    FRINT_S = auto()
    FRINT_D = auto()
    FMOV_S = auto()
    FMOV_D = auto()
    FSEL = auto()
    MOVGR2FR_W = auto()
    MOVGR2FR_D = auto()
    MOVGR2FRH_W = auto()
    MOVFR2GR_S = auto()
    MOVFR2GR_D = auto()
    MOVFRH2GR_S = auto()
    MOVGR2FCSR = auto()
    MOVFCSR2GR = auto()
    MOVFR2CF = auto()
    MOVCF2FR = auto()
    MOVGR2CF = auto()
    MOVCF2GR = auto()
    FLD_S = auto()
    FST_S = auto()
    FLD_D = auto()
    FST_D = auto()
    FLDX_S = auto()
    FLDX_D = auto()
    FSTX_S = auto()
    FSTX_D = auto()
    FLDGT_S = auto()
    FLDGT_D = auto()
    FLDLE_S = auto()
    FLDLE_D = auto()
    FSTGT_S = auto()
    FSTGT_D = auto()
    FSTLE_S = auto()
    FSTLE_D = auto()
    BEQZ = auto()
    BNEZ = auto()
    BCEQZ = auto()
    BCNEZ = auto()
    JIRL = auto()
    B = auto()
    BL = auto()
    BEQ = auto()
    BNE = auto()
    BLT = auto()
    BGE = auto()
    BLTU = auto()
    BGEU = auto()
    CSRRD = auto()
    CSRWR = auto()
    CSRXCHG = auto()
    IOCSRRD_B = auto()
    IOCSRRD_H = auto()
    IOCSRRD_W = auto()
    IOCSRRD_D = auto()
    IOCSRWR_B = auto()
    IOCSRWR_H = auto()
    IOCSRWR_W = auto()
    IOCSRWR_D = auto()
    TLBSRCH = auto()
    TLBRD = auto()
    TLBWR = auto()
    TLBFILL = auto()
    TLBCLR = auto()
    TLBFLUSH = auto()
    INVTLB = auto()
    CACOP = auto()
    LDDIR = auto()
    LDPTE = auto()
    ERTN = auto()
    IDLE = auto()
    DBCL = auto()
    VADD_B = auto()
    VADD_H = auto()
    VADD_W = auto()
    VADD_D = auto()
    VADD_Q = auto()
    VSUB_B = auto()
    VSUB_H = auto()
    VSUB_W = auto()
    VSUB_D = auto()
    VSUB_Q = auto()
    VADDI_BU = auto()
    VADDI_HU = auto()
    VADDI_WU = auto()
    VADDI_DU = auto()
    VSUBI_BU = auto()
    VSUBI_HU = auto()
    VSUBI_WU = auto()
    VSUBI_DU = auto()
    VNEG_B = auto()
    VNEG_H = auto()
    VNEG_W = auto()
    VNEG_D = auto()
    VSADD_B = auto()
    VSADD_H = auto()
    VSADD_W = auto()
    VSADD_D = auto()
    VSADD_BU = auto()
    VSADD_HU = auto()
    VSADD_WU = auto()
    VSADD_DU = auto()
    VSSUB_B = auto()
    VSSUB_H = auto()
    VSSUB_W = auto()
    VSSUB_D = auto()
    VSSUB_BU = auto()
    VSSUB_HU = auto()
    VSSUB_WU = auto()
    VSSUB_DU = auto()
    VHADDW_H_B = auto()
    VHADDW_W_H = auto()
    VHADDW_D_W = auto()
    VHADDW_Q_D = auto()
    VHADDW_HU_BU = auto()
    VHADDW_WU_HU = auto()
    VHADDW_DU_WU = auto()
    VHADDW_QU_DU = auto()
    VHSUBW_H_B = auto()
    VHSUBW_W_H = auto()
    VHSUBW_D_W = auto()
    VHSUBW_Q_D = auto()
    VHSUBW_HU_BU = auto()
    VHSUBW_WU_HU = auto()
    VHSUBW_DU_WU = auto()
    VHSUBW_QU_DU = auto()
    VADDWEV_H_B = auto()
    VADDWEV_W_H = auto()
    VADDWEV_D_W = auto()
    VADDWEV_Q_D = auto()
    VADDWOD_H_B = auto()
    VADDWOD_W_H = auto()
    VADDWOD_D_W = auto()
    VADDWOD_Q_D = auto()
    VSUBWEV_H_B = auto()
    VSUBWEV_W_H = auto()
    VSUBWEV_D_W = auto()
    VSUBWEV_Q_D = auto()
    VSUBWOD_H_B = auto()
    VSUBWOD_W_H = auto()
    VSUBWOD_D_W = auto()
    VSUBWOD_Q_D = auto()
    VADDWEV_H_BU = auto()
    VADDWEV_W_HU = auto()
    VADDWEV_D_WU = auto()
    VADDWEV_Q_DU = auto()
    VADDWOD_H_BU = auto()
    VADDWOD_W_HU = auto()
    VADDWOD_D_WU = auto()
    VADDWOD_Q_DU = auto()
    VSUBWEV_H_BU = auto()
    VSUBWEV_W_HU = auto()
    VSUBWEV_D_WU = auto()
    VSUBWEV_Q_DU = auto()
    VSUBWOD_H_BU = auto()
    VSUBWOD_W_HU = auto()
    VSUBWOD_D_WU = auto()
    VSUBWOD_Q_DU = auto()
    VADDWEV_H_BU_B = auto()
    VADDWEV_W_HU_H = auto()
    VADDWEV_D_WU_W = auto()
    VADDWEV_Q_DU_D = auto()
    VADDWOD_H_BU_B = auto()
    VADDWOD_W_HU_H = auto()
    VADDWOD_D_WU_W = auto()
    VADDWOD_Q_DU_D = auto()
    VAVG_B = auto()
    VAVG_H = auto()
    VAVG_W = auto()
    VAVG_D = auto()
    VAVG_BU = auto()
    VAVG_HU = auto()
    VAVG_WU = auto()
    VAVG_DU = auto()
    VAVGR_B = auto()
    VAVGR_H = auto()
    VAVGR_W = auto()
    VAVGR_D = auto()
    VAVGR_BU = auto()
    VAVGR_HU = auto()
    VAVGR_WU = auto()
    VAVGR_DU = auto()
    VABSD_B = auto()
    VABSD_H = auto()
    VABSD_W = auto()
    VABSD_D = auto()
    VABSD_BU = auto()
    VABSD_HU = auto()
    VABSD_WU = auto()
    VABSD_DU = auto()
    VADDA_B = auto()
    VADDA_H = auto()
    VADDA_W = auto()
    VADDA_D = auto()
    VMAX_B = auto()
    VMAX_H = auto()
    VMAX_W = auto()
    VMAX_D = auto()
    VMAXI_B = auto()
    VMAXI_H = auto()
    VMAXI_W = auto()
    VMAXI_D = auto()
    VMAX_BU = auto()
    VMAX_HU = auto()
    VMAX_WU = auto()
    VMAX_DU = auto()
    VMAXI_BU = auto()
    VMAXI_HU = auto()
    VMAXI_WU = auto()
    VMAXI_DU = auto()
    VMIN_B = auto()
    VMIN_H = auto()
    VMIN_W = auto()
    VMIN_D = auto()
    VMINI_B = auto()
    VMINI_H = auto()
    VMINI_W = auto()
    VMINI_D = auto()
    VMIN_BU = auto()
    VMIN_HU = auto()
    VMIN_WU = auto()
    VMIN_DU = auto()
    VMINI_BU = auto()
    VMINI_HU = auto()
    VMINI_WU = auto()
    VMINI_DU = auto()
    VMUL_B = auto()
    VMUL_H = auto()
    VMUL_W = auto()
    VMUL_D = auto()
    VMUH_B = auto()
    VMUH_H = auto()
    VMUH_W = auto()
    VMUH_D = auto()
    VMUH_BU = auto()
    VMUH_HU = auto()
    VMUH_WU = auto()
    VMUH_DU = auto()
    VMULWEV_H_B = auto()
    VMULWEV_W_H = auto()
    VMULWEV_D_W = auto()
    VMULWEV_Q_D = auto()
    VMULWOD_H_B = auto()
    VMULWOD_W_H = auto()
    VMULWOD_D_W = auto()
    VMULWOD_Q_D = auto()
    VMULWEV_H_BU = auto()
    VMULWEV_W_HU = auto()
    VMULWEV_D_WU = auto()
    VMULWEV_Q_DU = auto()
    VMULWOD_H_BU = auto()
    VMULWOD_W_HU = auto()
    VMULWOD_D_WU = auto()
    VMULWOD_Q_DU = auto()
    VMULWEV_H_BU_B = auto()
    VMULWEV_W_HU_H = auto()
    VMULWEV_D_WU_W = auto()
    VMULWEV_Q_DU_D = auto()
    VMULWOD_H_BU_B = auto()
    VMULWOD_W_HU_H = auto()
    VMULWOD_D_WU_W = auto()
    VMULWOD_Q_DU_D = auto()
    VMADD_B = auto()
    VMADD_H = auto()
    VMADD_W = auto()
    VMADD_D = auto()
    VMSUB_B = auto()
    VMSUB_H = auto()
    VMSUB_W = auto()
    VMSUB_D = auto()
    VMADDWEV_H_B = auto()
    VMADDWEV_W_H = auto()
    VMADDWEV_D_W = auto()
    VMADDWEV_Q_D = auto()
    VMADDWOD_H_B = auto()
    VMADDWOD_W_H = auto()
    VMADDWOD_D_W = auto()
    VMADDWOD_Q_D = auto()
    VMADDWEV_H_BU = auto()
    VMADDWEV_W_HU = auto()
    VMADDWEV_D_WU = auto()
    VMADDWEV_Q_DU = auto()
    VMADDWOD_H_BU = auto()
    VMADDWOD_W_HU = auto()
    VMADDWOD_D_WU = auto()
    VMADDWOD_Q_DU = auto()
    VMADDWEV_H_BU_B = auto()
    VMADDWEV_W_HU_H = auto()
    VMADDWEV_D_WU_W = auto()
    VMADDWEV_Q_DU_D = auto()
    VMADDWOD_H_BU_B = auto()
    VMADDWOD_W_HU_H = auto()
    VMADDWOD_D_WU_W = auto()
    VMADDWOD_Q_DU_D = auto()
    VDIV_B = auto()
    VDIV_H = auto()
    VDIV_W = auto()
    VDIV_D = auto()
    VDIV_BU = auto()
    VDIV_HU = auto()
    VDIV_WU = auto()
    VDIV_DU = auto()
    VMOD_B = auto()
    VMOD_H = auto()
    VMOD_W = auto()
    VMOD_D = auto()
    VMOD_BU = auto()
    VMOD_HU = auto()
    VMOD_WU = auto()
    VMOD_DU = auto()
    VSAT_B = auto()
    VSAT_H = auto()
    VSAT_W = auto()
    VSAT_D = auto()
    VSAT_BU = auto()
    VSAT_HU = auto()
    VSAT_WU = auto()
    VSAT_DU = auto()
    VEXTH_H_B = auto()
    VEXTH_W_H = auto()
    VEXTH_D_W = auto()
    VEXTH_Q_D = auto()
    VEXTH_HU_BU = auto()
    VEXTH_WU_HU = auto()
    VEXTH_DU_WU = auto()
    VEXTH_QU_DU = auto()
    VSIGNCOV_B = auto()
    VSIGNCOV_H = auto()
    VSIGNCOV_W = auto()
    VSIGNCOV_D = auto()
    VMSKLTZ_B = auto()
    VMSKLTZ_H = auto()
    VMSKLTZ_W = auto()
    VMSKLTZ_D = auto()
    VMSKGEZ_B = auto()
    VMSKNZ_B = auto()
    VLDI = auto()
    VAND_V = auto()
    VOR_V = auto()
    VXOR_V = auto()
    VNOR_V = auto()
    VANDN_V = auto()
    VORN_V = auto()
    VANDI_B = auto()
    VORI_B = auto()
    VXORI_B = auto()
    VNORI_B = auto()
    VSLL_B = auto()
    VSLL_H = auto()
    VSLL_W = auto()
    VSLL_D = auto()
    VSLLI_B = auto()
    VSLLI_H = auto()
    VSLLI_W = auto()
    VSLLI_D = auto()
    VSRL_B = auto()
    VSRL_H = auto()
    VSRL_W = auto()
    VSRL_D = auto()
    VSRLI_B = auto()
    VSRLI_H = auto()
    VSRLI_W = auto()
    VSRLI_D = auto()
    VSRA_B = auto()
    VSRA_H = auto()
    VSRA_W = auto()
    VSRA_D = auto()
    VSRAI_B = auto()
    VSRAI_H = auto()
    VSRAI_W = auto()
    VSRAI_D = auto()
    VROTR_B = auto()
    VROTR_H = auto()
    VROTR_W = auto()
    VROTR_D = auto()
    VROTRI_B = auto()
    VROTRI_H = auto()
    VROTRI_W = auto()
    VROTRI_D = auto()
    VSLLWIL_H_B = auto()
    VSLLWIL_W_H = auto()
    VSLLWIL_D_W = auto()
    VEXTL_Q_D = auto()
    VSLLWIL_HU_BU = auto()
    VSLLWIL_WU_HU = auto()
    VSLLWIL_DU_WU = auto()
    VEXTL_QU_DU = auto()
    VSRLR_B = auto()
    VSRLR_H = auto()
    VSRLR_W = auto()
    VSRLR_D = auto()
    VSRLRI_B = auto()
    VSRLRI_H = auto()
    VSRLRI_W = auto()
    VSRLRI_D = auto()
    VSRAR_B = auto()
    VSRAR_H = auto()
    VSRAR_W = auto()
    VSRAR_D = auto()
    VSRARI_B = auto()
    VSRARI_H = auto()
    VSRARI_W = auto()
    VSRARI_D = auto()
    VSRLN_B_H = auto()
    VSRLN_H_W = auto()
    VSRLN_W_D = auto()
    VSRAN_B_H = auto()
    VSRAN_H_W = auto()
    VSRAN_W_D = auto()
    VSRLNI_B_H = auto()
    VSRLNI_H_W = auto()
    VSRLNI_W_D = auto()
    VSRLNI_D_Q = auto()
    VSRANI_B_H = auto()
    VSRANI_H_W = auto()
    VSRANI_W_D = auto()
    VSRANI_D_Q = auto()
    VSRLRN_B_H = auto()
    VSRLRN_H_W = auto()
    VSRLRN_W_D = auto()
    VSRARN_B_H = auto()
    VSRARN_H_W = auto()
    VSRARN_W_D = auto()
    VSRLRNI_B_H = auto()
    VSRLRNI_H_W = auto()
    VSRLRNI_W_D = auto()
    VSRLRNI_D_Q = auto()
    VSRARNI_B_H = auto()
    VSRARNI_H_W = auto()
    VSRARNI_W_D = auto()
    VSRARNI_D_Q = auto()
    VSSRLN_B_H = auto()
    VSSRLN_H_W = auto()
    VSSRLN_W_D = auto()
    VSSRAN_B_H = auto()
    VSSRAN_H_W = auto()
    VSSRAN_W_D = auto()
    VSSRLN_BU_H = auto()
    VSSRLN_HU_W = auto()
    VSSRLN_WU_D = auto()
    VSSRAN_BU_H = auto()
    VSSRAN_HU_W = auto()
    VSSRAN_WU_D = auto()
    VSSRLNI_B_H = auto()
    VSSRLNI_H_W = auto()
    VSSRLNI_W_D = auto()
    VSSRLNI_D_Q = auto()
    VSSRANI_B_H = auto()
    VSSRANI_H_W = auto()
    VSSRANI_W_D = auto()
    VSSRANI_D_Q = auto()
    VSSRLNI_BU_H = auto()
    VSSRLNI_HU_W = auto()
    VSSRLNI_WU_D = auto()
    VSSRLNI_DU_Q = auto()
    VSSRANI_BU_H = auto()
    VSSRANI_HU_W = auto()
    VSSRANI_WU_D = auto()
    VSSRANI_DU_Q = auto()
    VSSRLRN_B_H = auto()
    VSSRLRN_H_W = auto()
    VSSRLRN_W_D = auto()
    VSSRARN_B_H = auto()
    VSSRARN_H_W = auto()
    VSSRARN_W_D = auto()
    VSSRLRN_BU_H = auto()
    VSSRLRN_HU_W = auto()
    VSSRLRN_WU_D = auto()
    VSSRARN_BU_H = auto()
    VSSRARN_HU_W = auto()
    VSSRARN_WU_D = auto()
    VSSRLRNI_B_H = auto()
    VSSRLRNI_H_W = auto()
    VSSRLRNI_W_D = auto()
    VSSRLRNI_D_Q = auto()
    VSSRARNI_B_H = auto()
    VSSRARNI_H_W = auto()
    VSSRARNI_W_D = auto()
    VSSRARNI_D_Q = auto()
    VSSRLRNI_BU_H = auto()
    VSSRLRNI_HU_W = auto()
    VSSRLRNI_WU_D = auto()
    VSSRLRNI_DU_Q = auto()
    VSSRARNI_BU_H = auto()
    VSSRARNI_HU_W = auto()
    VSSRARNI_WU_D = auto()
    VSSRARNI_DU_Q = auto()
    VCLO_B = auto()
    VCLO_H = auto()
    VCLO_W = auto()
    VCLO_D = auto()
    VCLZ_B = auto()
    VCLZ_H = auto()
    VCLZ_W = auto()
    VCLZ_D = auto()
    VPCNT_B = auto()
    VPCNT_H = auto()
    VPCNT_W = auto()
    VPCNT_D = auto()
    VBITCLR_B = auto()
    VBITCLR_H = auto()
    VBITCLR_W = auto()
    VBITCLR_D = auto()
    VBITCLRI_B = auto()
    VBITCLRI_H = auto()
    VBITCLRI_W = auto()
    VBITCLRI_D = auto()
    VBITSET_B = auto()
    VBITSET_H = auto()
    VBITSET_W = auto()
    VBITSET_D = auto()
    VBITSETI_B = auto()
    VBITSETI_H = auto()
    VBITSETI_W = auto()
    VBITSETI_D = auto()
    VBITREV_B = auto()
    VBITREV_H = auto()
    VBITREV_W = auto()
    VBITREV_D = auto()
    VBITREVI_B = auto()
    VBITREVI_H = auto()
    VBITREVI_W = auto()
    VBITREVI_D = auto()
    VFRSTP_B = auto()
    VFRSTP_H = auto()
    VFRSTPI_B = auto()
    VFRSTPI_H = auto()
    VFADD_S = auto()
    VFADD_D = auto()
    VFSUB_S = auto()
    VFSUB_D = auto()
    VFMUL_S = auto()
    VFMUL_D = auto()
    VFDIV_S = auto()
    VFDIV_D = auto()
    VFMADD_S = auto()
    VFMADD_D = auto()
    VFMSUB_S = auto()
    VFMSUB_D = auto()
    VFNMADD_S = auto()
    VFNMADD_D = auto()
    VFNMSUB_S = auto()
    VFNMSUB_D = auto()
    VFMAX_S = auto()
    VFMAX_D = auto()
    VFMIN_S = auto()
    VFMIN_D = auto()
    VFMAXA_S = auto()
    VFMAXA_D = auto()
    VFMINA_S = auto()
    VFMINA_D = auto()
    VFLOGB_S = auto()
    VFLOGB_D = auto()
    VFCLASS_S = auto()
    VFCLASS_D = auto()
    VFSQRT_S = auto()
    VFSQRT_D = auto()
    VFRECIP_S = auto()
    VFRECIP_D = auto()
    VFRSQRT_S = auto()
    VFRSQRT_D = auto()
    VFCVTL_S_H = auto()
    VFCVTH_S_H = auto()
    VFCVTL_D_S = auto()
    VFCVTH_D_S = auto()
    VFCVT_H_S = auto()
    VFCVT_S_D = auto()
    VFRINT_S = auto()
    VFRINT_D = auto()
    VFRINTRM_S = auto()
    VFRINTRM_D = auto()
    VFRINTRP_S = auto()
    VFRINTRP_D = auto()
    VFRINTRZ_S = auto()
    VFRINTRZ_D = auto()
    VFRINTRNE_S = auto()
    VFRINTRNE_D = auto()
    VFTINT_W_S = auto()
    VFTINT_L_D = auto()
    VFTINTRM_W_S = auto()
    VFTINTRM_L_D = auto()
    VFTINTRP_W_S = auto()
    VFTINTRP_L_D = auto()
    VFTINTRZ_W_S = auto()
    VFTINTRZ_L_D = auto()
    VFTINTRNE_W_S = auto()
    VFTINTRNE_L_D = auto()
    VFTINT_WU_S = auto()
    VFTINT_LU_D = auto()
    VFTINTRZ_WU_S = auto()
    VFTINTRZ_LU_D = auto()
    VFTINT_W_D = auto()
    VFTINTRM_W_D = auto()
    VFTINTRP_W_D = auto()
    VFTINTRZ_W_D = auto()
    VFTINTRNE_W_D = auto()
    VFTINTL_L_S = auto()
    VFTINTH_L_S = auto()
    VFTINTRML_L_S = auto()
    VFTINTRMH_L_S = auto()
    VFTINTRPL_L_S = auto()
    VFTINTRPH_L_S = auto()
    VFTINTRZL_L_S = auto()
    VFTINTRZH_L_S = auto()
    VFTINTRNEL_L_S = auto()
    VFTINTRNEH_L_S = auto()
    VFFINT_S_W = auto()
    VFFINT_S_WU = auto()
    VFFINT_D_L = auto()
    VFFINT_D_LU = auto()
    VFFINTL_D_W = auto()
    VFFINTH_D_W = auto()
    VFFINT_S_L = auto()
    VSEQ_B = auto()
    VSEQ_H = auto()
    VSEQ_W = auto()
    VSEQ_D = auto()
    VSEQI_B = auto()
    VSEQI_H = auto()
    VSEQI_W = auto()
    VSEQI_D = auto()
    VSLE_B = auto()
    VSLE_H = auto()
    VSLE_W = auto()
    VSLE_D = auto()
    VSLEI_B = auto()
    VSLEI_H = auto()
    VSLEI_W = auto()
    VSLEI_D = auto()
    VSLE_BU = auto()
    VSLE_HU = auto()
    VSLE_WU = auto()
    VSLE_DU = auto()
    VSLEI_BU = auto()
    VSLEI_HU = auto()
    VSLEI_WU = auto()
    VSLEI_DU = auto()
    VSLT_B = auto()
    VSLT_H = auto()
    VSLT_W = auto()
    VSLT_D = auto()
    VSLTI_B = auto()
    VSLTI_H = auto()
    VSLTI_W = auto()
    VSLTI_D = auto()
    VSLT_BU = auto()
    VSLT_HU = auto()
    VSLT_WU = auto()
    VSLT_DU = auto()
    VSLTI_BU = auto()
    VSLTI_HU = auto()
    VSLTI_WU = auto()
    VSLTI_DU = auto()
    VFCMP_COND_S = auto()
    VFCMP_COND_D = auto()
    VBITSEL_V = auto()
    VBITSELI_B = auto()
    VSETEQZ_V = auto()
    VSETNEZ_V = auto()
    VSETANYEQZ_B = auto()
    VSETANYEQZ_H = auto()
    VSETANYEQZ_W = auto()
    VSETANYEQZ_D = auto()
    VSETALLNEZ_B = auto()
    VSETALLNEZ_H = auto()
    VSETALLNEZ_W = auto()
    VSETALLNEZ_D = auto()
    VINSGR2VR_B = auto()
    VINSGR2VR_H = auto()
    VINSGR2VR_W = auto()
    VINSGR2VR_D = auto()
    VPICKVE2GR_B = auto()
    VPICKVE2GR_H = auto()
    VPICKVE2GR_W = auto()
    VPICKVE2GR_D = auto()
    VPICKVE2GR_BU = auto()
    VPICKVE2GR_HU = auto()
    VPICKVE2GR_WU = auto()
    VPICKVE2GR_DU = auto()
    VREPLGR2VR_B = auto()
    VREPLGR2VR_H = auto()
    VREPLGR2VR_W = auto()
    VREPLGR2VR_D = auto()
    VREPLVE_B = auto()
    VREPLVE_H = auto()
    VREPLVE_W = auto()
    VREPLVE_D = auto()
    VREPLVEI_B = auto()
    VREPLVEI_H = auto()
    VREPLVEI_W = auto()
    VREPLVEI_D = auto()
    VBSLL_V = auto()
    VBSRL_V = auto()
    VPACKEV_B = auto()
    VPACKEV_H = auto()
    VPACKEV_W = auto()
    VPACKEV_D = auto()
    VPACKOD_B = auto()
    VPACKOD_H = auto()
    VPACKOD_W = auto()
    VPACKOD_D = auto()
    VPICKEV_B = auto()
    VPICKEV_H = auto()
    VPICKEV_W = auto()
    VPICKEV_D = auto()
    VPICKOD_B = auto()
    VPICKOD_H = auto()
    VPICKOD_W = auto()
    VPICKOD_D = auto()
    VILVL_B = auto()
    VILVL_H = auto()
    VILVL_W = auto()
    VILVL_D = auto()
    VILVH_B = auto()
    VILVH_H = auto()
    VILVH_W = auto()
    VILVH_D = auto()
    VSHUF_B = auto()
    VSHUF_H = auto()
    VSHUF_W = auto()
    VSHUF_D = auto()
    VSHUF4I_B = auto()
    VSHUF4I_H = auto()
    VSHUF4I_W = auto()
    VSHUF4I_D = auto()
    VPERMI_W = auto()
    VEXTRINS_D = auto()
    VEXTRINS_W = auto()
    VEXTRINS_H = auto()
    VEXTRINS_B = auto()
    VLD = auto()
    VST = auto()
    VLDX = auto()
    VSTX = auto()
    VLDREPL_D = auto()
    VLDREPL_W = auto()
    VLDREPL_H = auto()
    VLDREPL_B = auto()
    VSTELM_D = auto()
    VSTELM_W = auto()
    VSTELM_H = auto()
    VSTELM_B = auto()
    XVADD_B = auto()
    XVADD_H = auto()
    XVADD_W = auto()
    XVADD_D = auto()
    XVADD_Q = auto()
    XVSUB_B = auto()
    XVSUB_H = auto()
    XVSUB_W = auto()
    XVSUB_D = auto()
    XVSUB_Q = auto()
    XVADDI_BU = auto()
    XVADDI_HU = auto()
    XVADDI_WU = auto()
    XVADDI_DU = auto()
    XVSUBI_BU = auto()
    XVSUBI_HU = auto()
    XVSUBI_WU = auto()
    XVSUBI_DU = auto()
    XVNEG_B = auto()
    XVNEG_H = auto()
    XVNEG_W = auto()
    XVNEG_D = auto()
    XVSADD_B = auto()
    XVSADD_H = auto()
    XVSADD_W = auto()
    XVSADD_D = auto()
    XVSADD_BU = auto()
    XVSADD_HU = auto()
    XVSADD_WU = auto()
    XVSADD_DU = auto()
    XVSSUB_B = auto()
    XVSSUB_H = auto()
    XVSSUB_W = auto()
    XVSSUB_D = auto()
    XVSSUB_BU = auto()
    XVSSUB_HU = auto()
    XVSSUB_WU = auto()
    XVSSUB_DU = auto()
    XVHADDW_H_B = auto()
    XVHADDW_W_H = auto()
    XVHADDW_D_W = auto()
    XVHADDW_Q_D = auto()
    XVHADDW_HU_BU = auto()
    XVHADDW_WU_HU = auto()
    XVHADDW_DU_WU = auto()
    XVHADDW_QU_DU = auto()
    XVHSUBW_H_B = auto()
    XVHSUBW_W_H = auto()
    XVHSUBW_D_W = auto()
    XVHSUBW_Q_D = auto()
    XVHSUBW_HU_BU = auto()
    XVHSUBW_WU_HU = auto()
    XVHSUBW_DU_WU = auto()
    XVHSUBW_QU_DU = auto()
    XVADDWEV_H_B = auto()
    XVADDWEV_W_H = auto()
    XVADDWEV_D_W = auto()
    XVADDWEV_Q_D = auto()
    XVADDWOD_H_B = auto()
    XVADDWOD_W_H = auto()
    XVADDWOD_D_W = auto()
    XVADDWOD_Q_D = auto()
    XVSUBWEV_H_B = auto()
    XVSUBWEV_W_H = auto()
    XVSUBWEV_D_W = auto()
    XVSUBWEV_Q_D = auto()
    XVSUBWOD_H_B = auto()
    XVSUBWOD_W_H = auto()
    XVSUBWOD_D_W = auto()
    XVSUBWOD_Q_D = auto()
    XVADDWEV_H_BU = auto()
    XVADDWEV_W_HU = auto()
    XVADDWEV_D_WU = auto()
    XVADDWEV_Q_DU = auto()
    XVADDWOD_H_BU = auto()
    XVADDWOD_W_HU = auto()
    XVADDWOD_D_WU = auto()
    XVADDWOD_Q_DU = auto()
    XVSUBWEV_H_BU = auto()
    XVSUBWEV_W_HU = auto()
    XVSUBWEV_D_WU = auto()
    XVSUBWEV_Q_DU = auto()
    XVSUBWOD_H_BU = auto()
    XVSUBWOD_W_HU = auto()
    XVSUBWOD_D_WU = auto()
    XVSUBWOD_Q_DU = auto()
    XVADDWEV_H_BU_B = auto()
    XVADDWEV_W_HU_H = auto()
    XVADDWEV_D_WU_W = auto()
    XVADDWEV_Q_DU_D = auto()
    XVADDWOD_H_BU_B = auto()
    XVADDWOD_W_HU_H = auto()
    XVADDWOD_D_WU_W = auto()
    XVADDWOD_Q_DU_D = auto()
    XVAVG_B = auto()
    XVAVG_H = auto()
    XVAVG_W = auto()
    XVAVG_D = auto()
    XVAVG_BU = auto()
    XVAVG_HU = auto()
    XVAVG_WU = auto()
    XVAVG_DU = auto()
    XVAVGR_B = auto()
    XVAVGR_H = auto()
    XVAVGR_W = auto()
    XVAVGR_D = auto()
    XVAVGR_BU = auto()
    XVAVGR_HU = auto()
    XVAVGR_WU = auto()
    XVAVGR_DU = auto()
    XVABSD_B = auto()
    XVABSD_H = auto()
    XVABSD_W = auto()
    XVABSD_D = auto()
    XVABSD_BU = auto()
    XVABSD_HU = auto()
    XVABSD_WU = auto()
    XVABSD_DU = auto()
    XVADDA_B = auto()
    XVADDA_H = auto()
    XVADDA_W = auto()
    XVADDA_D = auto()
    XVMAX_B = auto()
    XVMAX_H = auto()
    XVMAX_W = auto()
    XVMAX_D = auto()
    XVMAX_BU = auto()
    XVMAX_HU = auto()
    XVMAX_WU = auto()
    XVMAX_DU = auto()
    XVMAXI_B = auto()
    XVMAXI_H = auto()
    XVMAXI_W = auto()
    XVMAXI_D = auto()
    XVMAXI_BU = auto()
    XVMAXI_HU = auto()
    XVMAXI_WU = auto()
    XVMAXI_DU = auto()
    XVMIN_B = auto()
    XVMIN_H = auto()
    XVMIN_W = auto()
    XVMIN_D = auto()
    XVMIN_BU = auto()
    XVMIN_HU = auto()
    XVMIN_WU = auto()
    XVMIN_DU = auto()
    XVMINI_B = auto()
    XVMINI_H = auto()
    XVMINI_W = auto()
    XVMINI_D = auto()
    XVMINI_BU = auto()
    XVMINI_HU = auto()
    XVMINI_WU = auto()
    XVMINI_DU = auto()
    XVMUL_B = auto()
    XVMUL_H = auto()
    XVMUL_W = auto()
    XVMUL_D = auto()
    XVMUH_B = auto()
    XVMUH_H = auto()
    XVMUH_W = auto()
    XVMUH_D = auto()
    XVMUH_BU = auto()
    XVMUH_HU = auto()
    XVMUH_WU = auto()
    XVMUH_DU = auto()
    XVMULWEV_H_B = auto()
    XVMULWEV_W_H = auto()
    XVMULWEV_D_W = auto()
    XVMULWEV_Q_D = auto()
    XVMULWOD_H_B = auto()
    XVMULWOD_W_H = auto()
    XVMULWOD_D_W = auto()
    XVMULWOD_Q_D = auto()
    XVMULWEV_H_BU = auto()
    XVMULWEV_W_HU = auto()
    XVMULWEV_D_WU = auto()
    XVMULWEV_Q_DU = auto()
    XVMULWOD_H_BU = auto()
    XVMULWOD_W_HU = auto()
    XVMULWOD_D_WU = auto()
    XVMULWOD_Q_DU = auto()
    XVMULWEV_H_BU_B = auto()
    XVMULWEV_W_HU_H = auto()
    XVMULWEV_D_WU_W = auto()
    XVMULWEV_Q_DU_D = auto()
    XVMULWOD_H_BU_B = auto()
    XVMULWOD_W_HU_H = auto()
    XVMULWOD_D_WU_W = auto()
    XVMULWOD_Q_DU_D = auto()
    XVMADD_B = auto()
    XVMADD_H = auto()
    XVMADD_W = auto()
    XVMADD_D = auto()
    XVMSUB_B = auto()
    XVMSUB_H = auto()
    XVMSUB_W = auto()
    XVMSUB_D = auto()
    XVMADDWEV_H_B = auto()
    XVMADDWEV_W_H = auto()
    XVMADDWEV_D_W = auto()
    XVMADDWEV_Q_D = auto()
    XVMADDWOD_H_B = auto()
    XVMADDWOD_W_H = auto()
    XVMADDWOD_D_W = auto()
    XVMADDWOD_Q_D = auto()
    XVMADDWEV_H_BU = auto()
    XVMADDWEV_W_HU = auto()
    XVMADDWEV_D_WU = auto()
    XVMADDWEV_Q_DU = auto()
    XVMADDWOD_H_BU = auto()
    XVMADDWOD_W_HU = auto()
    XVMADDWOD_D_WU = auto()
    XVMADDWOD_Q_DU = auto()
    XVMADDWEV_H_BU_B = auto()
    XVMADDWEV_W_HU_H = auto()
    XVMADDWEV_D_WU_W = auto()
    XVMADDWEV_Q_DU_D = auto()
    XVMADDWOD_H_BU_B = auto()
    XVMADDWOD_W_HU_H = auto()
    XVMADDWOD_D_WU_W = auto()
    XVMADDWOD_Q_DU_D = auto()
    XVDIV_B = auto()
    XVDIV_H = auto()
    XVDIV_W = auto()
    XVDIV_D = auto()
    XVMOD_B = auto()
    XVMOD_H = auto()
    XVMOD_W = auto()
    XVMOD_D = auto()
    XVDIV_BU = auto()
    XVDIV_HU = auto()
    XVDIV_WU = auto()
    XVDIV_DU = auto()
    XVMOD_BU = auto()
    XVMOD_HU = auto()
    XVMOD_WU = auto()
    XVMOD_DU = auto()
    XVSAT_B = auto()
    XVSAT_H = auto()
    XVSAT_W = auto()
    XVSAT_D = auto()
    XVSAT_BU = auto()
    XVSAT_HU = auto()
    XVSAT_WU = auto()
    XVSAT_DU = auto()
    XVEXTH_H_B = auto()
    XVEXTH_W_H = auto()
    XVEXTH_D_W = auto()
    XVEXTH_Q_D = auto()
    XVEXTH_HU_BU = auto()
    XVEXTH_WU_HU = auto()
    XVEXTH_DU_WU = auto()
    XVEXTH_QU_DU = auto()
    VEXT2XV_H_B = auto()
    VEXT2XV_W_B = auto()
    VEXT2XV_D_B = auto()
    VEXT2XV_W_H = auto()
    VEXT2XV_D_H = auto()
    VEXT2XV_D_W = auto()
    VEXT2XV_HU_BU = auto()
    VEXT2XV_WU_BU = auto()
    VEXT2XV_DU_BU = auto()
    VEXT2XV_WU_HU = auto()
    VEXT2XV_DU_HU = auto()
    VEXT2XV_DU_WU = auto()
    XVSIGNCOV_B = auto()
    XVSIGNCOV_H = auto()
    XVSIGNCOV_W = auto()
    XVSIGNCOV_D = auto()
    XVMSKLTZ_B = auto()
    XVMSKLTZ_H = auto()
    XVMSKLTZ_W = auto()
    XVMSKLTZ_D = auto()
    XVMSKGEZ_B = auto()
    XVMSKNZ_B = auto()
    XVLDI = auto()
    XVAND_V = auto()
    XVOR_V = auto()
    XVXOR_V = auto()
    XVNOR_V = auto()
    XVANDN_V = auto()
    XVORN_V = auto()
    XVANDI_B = auto()
    XVORI_B = auto()
    XVXORI_B = auto()
    XVNORI_B = auto()
    XVSLL_B = auto()
    XVSLL_H = auto()
    XVSLL_W = auto()
    XVSLL_D = auto()
    XVSLLI_B = auto()
    XVSLLI_H = auto()
    XVSLLI_W = auto()
    XVSLLI_D = auto()
    XVSRL_B = auto()
    XVSRL_H = auto()
    XVSRL_W = auto()
    XVSRL_D = auto()
    XVSRLI_B = auto()
    XVSRLI_H = auto()
    XVSRLI_W = auto()
    XVSRLI_D = auto()
    XVSRA_B = auto()
    XVSRA_H = auto()
    XVSRA_W = auto()
    XVSRA_D = auto()
    XVSRAI_B = auto()
    XVSRAI_H = auto()
    XVSRAI_W = auto()
    XVSRAI_D = auto()
    XVROTR_B = auto()
    XVROTR_H = auto()
    XVROTR_W = auto()
    XVROTR_D = auto()
    XVROTRI_B = auto()
    XVROTRI_H = auto()
    XVROTRI_W = auto()
    XVROTRI_D = auto()
    XVSLLWIL_H_B = auto()
    XVSLLWIL_W_H = auto()
    XVSLLWIL_D_W = auto()
    XVEXTL_Q_D = auto()
    XVSLLWIL_HU_BU = auto()
    XVSLLWIL_WU_HU = auto()
    XVSLLWIL_DU_WU = auto()
    XVEXTL_QU_DU = auto()
    XVSRLR_B = auto()
    XVSRLR_H = auto()
    XVSRLR_W = auto()
    XVSRLR_D = auto()
    XVSRLRI_B = auto()
    XVSRLRI_H = auto()
    XVSRLRI_W = auto()
    XVSRLRI_D = auto()
    XVSRAR_B = auto()
    XVSRAR_H = auto()
    XVSRAR_W = auto()
    XVSRAR_D = auto()
    XVSRARI_B = auto()
    XVSRARI_H = auto()
    XVSRARI_W = auto()
    XVSRARI_D = auto()
    XVSRLN_B_H = auto()
    XVSRLN_H_W = auto()
    XVSRLN_W_D = auto()
    XVSRAN_B_H = auto()
    XVSRAN_H_W = auto()
    XVSRAN_W_D = auto()
    XVSRLNI_B_H = auto()
    XVSRLNI_H_W = auto()
    XVSRLNI_W_D = auto()
    XVSRLNI_D_Q = auto()
    XVSRANI_B_H = auto()
    XVSRANI_H_W = auto()
    XVSRANI_W_D = auto()
    XVSRANI_D_Q = auto()
    XVSRLRN_B_H = auto()
    XVSRLRN_H_W = auto()
    XVSRLRN_W_D = auto()
    XVSRARN_B_H = auto()
    XVSRARN_H_W = auto()
    XVSRARN_W_D = auto()
    XVSRLRNI_B_H = auto()
    XVSRLRNI_H_W = auto()
    XVSRLRNI_W_D = auto()
    XVSRLRNI_D_Q = auto()
    XVSRARNI_B_H = auto()
    XVSRARNI_H_W = auto()
    XVSRARNI_W_D = auto()
    XVSRARNI_D_Q = auto()
    XVSSRLN_B_H = auto()
    XVSSRLN_H_W = auto()
    XVSSRLN_W_D = auto()
    XVSSRAN_B_H = auto()
    XVSSRAN_H_W = auto()
    XVSSRAN_W_D = auto()
    XVSSRLN_BU_H = auto()
    XVSSRLN_HU_W = auto()
    XVSSRLN_WU_D = auto()
    XVSSRAN_BU_H = auto()
    XVSSRAN_HU_W = auto()
    XVSSRAN_WU_D = auto()
    XVSSRLNI_B_H = auto()
    XVSSRLNI_H_W = auto()
    XVSSRLNI_W_D = auto()
    XVSSRLNI_D_Q = auto()
    XVSSRANI_B_H = auto()
    XVSSRANI_H_W = auto()
    XVSSRANI_W_D = auto()
    XVSSRANI_D_Q = auto()
    XVSSRLNI_BU_H = auto()
    XVSSRLNI_HU_W = auto()
    XVSSRLNI_WU_D = auto()
    XVSSRLNI_DU_Q = auto()
    XVSSRANI_BU_H = auto()
    XVSSRANI_HU_W = auto()
    XVSSRANI_WU_D = auto()
    XVSSRANI_DU_Q = auto()
    XVSSRLRN_B_H = auto()
    XVSSRLRN_H_W = auto()
    XVSSRLRN_W_D = auto()
    XVSSRARN_B_H = auto()
    XVSSRARN_H_W = auto()
    XVSSRARN_W_D = auto()
    XVSSRLRN_BU_H = auto()
    XVSSRLRN_HU_W = auto()
    XVSSRLRN_WU_D = auto()
    XVSSRARN_BU_H = auto()
    XVSSRARN_HU_W = auto()
    XVSSRARN_WU_D = auto()
    XVSSRLRNI_B_H = auto()
    XVSSRLRNI_H_W = auto()
    XVSSRLRNI_W_D = auto()
    XVSSRLRNI_D_Q = auto()
    XVSSRARNI_B_H = auto()
    XVSSRARNI_H_W = auto()
    XVSSRARNI_W_D = auto()
    XVSSRARNI_D_Q = auto()
    XVSSRLRNI_BU_H = auto()
    XVSSRLRNI_HU_W = auto()
    XVSSRLRNI_WU_D = auto()
    XVSSRLRNI_DU_Q = auto()
    XVSSRARNI_BU_H = auto()
    XVSSRARNI_HU_W = auto()
    XVSSRARNI_WU_D = auto()
    XVSSRARNI_DU_Q = auto()
    XVCLO_B = auto()
    XVCLO_H = auto()
    XVCLO_W = auto()
    XVCLO_D = auto()
    XVCLZ_B = auto()
    XVCLZ_H = auto()
    XVCLZ_W = auto()
    XVCLZ_D = auto()
    XVPCNT_B = auto()
    XVPCNT_H = auto()
    XVPCNT_W = auto()
    XVPCNT_D = auto()
    XVBITCLR_B = auto()
    XVBITCLR_H = auto()
    XVBITCLR_W = auto()
    XVBITCLR_D = auto()
    XVBITCLRI_B = auto()
    XVBITCLRI_H = auto()
    XVBITCLRI_W = auto()
    XVBITCLRI_D = auto()
    XVBITSET_B = auto()
    XVBITSET_H = auto()
    XVBITSET_W = auto()
    XVBITSET_D = auto()
    XVBITSETI_B = auto()
    XVBITSETI_H = auto()
    XVBITSETI_W = auto()
    XVBITSETI_D = auto()
    XVBITREV_B = auto()
    XVBITREV_H = auto()
    XVBITREV_W = auto()
    XVBITREV_D = auto()
    XVBITREVI_B = auto()
    XVBITREVI_H = auto()
    XVBITREVI_W = auto()
    XVBITREVI_D = auto()
    XVFRSTP_B = auto()
    XVFRSTP_H = auto()
    XVFRSTPI_B = auto()
    XVFRSTPI_H = auto()
    XVFADD_S = auto()
    XVFADD_D = auto()
    XVFSUB_S = auto()
    XVFSUB_D = auto()
    XVFMUL_S = auto()
    XVFMUL_D = auto()
    XVFDIV_S = auto()
    XVFDIV_D = auto()
    XVFMADD_S = auto()
    XVFMADD_D = auto()
    XVFMSUB_S = auto()
    XVFMSUB_D = auto()
    XVFNMADD_S = auto()
    XVFNMADD_D = auto()
    XVFNMSUB_S = auto()
    XVFNMSUB_D = auto()
    XVFMAX_S = auto()
    XVFMAX_D = auto()
    XVFMIN_S = auto()
    XVFMIN_D = auto()
    XVFMAXA_S = auto()
    XVFMAXA_D = auto()
    XVFMINA_S = auto()
    XVFMINA_D = auto()
    XVFLOGB_S = auto()
    XVFLOGB_D = auto()
    XVFCLASS_S = auto()
    XVFCLASS_D = auto()
    XVFSQRT_S = auto()
    XVFSQRT_D = auto()
    XVFRECIP_S = auto()
    XVFRECIP_D = auto()
    XVFRSQRT_S = auto()
    XVFRSQRT_D = auto()
    XVFCVTL_S_H = auto()
    XVFCVTH_S_H = auto()
    XVFCVTL_D_S = auto()
    XVFCVTH_D_S = auto()
    XVFCVT_H_S = auto()
    XVFCVT_S_D = auto()
    XVFRINTRNE_S = auto()
    XVFRINTRNE_D = auto()
    XVFRINTRZ_S = auto()
    XVFRINTRZ_D = auto()
    XVFRINTRP_S = auto()
    XVFRINTRP_D = auto()
    XVFRINTRM_S = auto()
    XVFRINTRM_D = auto()
    XVFRINT_S = auto()
    XVFRINT_D = auto()
    XVFTINTRNE_W_S = auto()
    XVFTINTRNE_L_D = auto()
    XVFTINTRZ_W_S = auto()
    XVFTINTRZ_L_D = auto()
    XVFTINTRP_W_S = auto()
    XVFTINTRP_L_D = auto()
    XVFTINTRM_W_S = auto()
    XVFTINTRM_L_D = auto()
    XVFTINT_W_S = auto()
    XVFTINT_L_D = auto()
    XVFTINTRZ_WU_S = auto()
    XVFTINTRZ_LU_D = auto()
    XVFTINT_WU_S = auto()
    XVFTINT_LU_D = auto()
    XVFTINTRNE_W_D = auto()
    XVFTINTRZ_W_D = auto()
    XVFTINTRP_W_D = auto()
    XVFTINTRM_W_D = auto()
    XVFTINT_W_D = auto()
    XVFTINTRNEL_L_S = auto()
    XVFTINTRNEH_L_S = auto()
    XVFTINTRZL_L_S = auto()
    XVFTINTRZH_L_S = auto()
    XVFTINTRPL_L_S = auto()
    XVFTINTRPH_L_S = auto()
    XVFTINTRML_L_S = auto()
    XVFTINTRMH_L_S = auto()
    XVFTINTL_L_S = auto()
    XVFTINTH_L_S = auto()
    XVFFINT_S_W = auto()
    XVFFINT_D_L = auto()
    XVFFINT_S_WU = auto()
    XVFFINT_D_LU = auto()
    XVFFINTL_D_W = auto()
    XVFFINTH_D_W = auto()
    XVFFINT_S_L = auto()
    XVSEQ_B = auto()
    XVSEQ_H = auto()
    XVSEQ_W = auto()
    XVSEQ_D = auto()
    XVSEQI_B = auto()
    XVSEQI_H = auto()
    XVSEQI_W = auto()
    XVSEQI_D = auto()
    XVSLE_B = auto()
    XVSLE_H = auto()
    XVSLE_W = auto()
    XVSLE_D = auto()
    XVSLEI_B = auto()
    XVSLEI_H = auto()
    XVSLEI_W = auto()
    XVSLEI_D = auto()
    XVSLE_BU = auto()
    XVSLE_HU = auto()
    XVSLE_WU = auto()
    XVSLE_DU = auto()
    XVSLEI_BU = auto()
    XVSLEI_HU = auto()
    XVSLEI_WU = auto()
    XVSLEI_DU = auto()
    XVSLT_B = auto()
    XVSLT_H = auto()
    XVSLT_W = auto()
    XVSLT_D = auto()
    XVSLTI_B = auto()
    XVSLTI_H = auto()
    XVSLTI_W = auto()
    XVSLTI_D = auto()
    XVSLT_BU = auto()
    XVSLT_HU = auto()
    XVSLT_WU = auto()
    XVSLT_DU = auto()
    XVSLTI_BU = auto()
    XVSLTI_HU = auto()
    XVSLTI_WU = auto()
    XVSLTI_DU = auto()
    XVFCMP_COND_S = auto()
    XVFCMP_COND_D = auto()
    XVBITSEL_V = auto()
    XVBITSELI_B = auto()
    XVSETEQZ_V = auto()
    XVSETNEZ_V = auto()
    XVSETANYEQZ_B = auto()
    XVSETANYEQZ_H = auto()
    XVSETANYEQZ_W = auto()
    XVSETANYEQZ_D = auto()
    XVSETALLNEZ_B = auto()
    XVSETALLNEZ_H = auto()
    XVSETALLNEZ_W = auto()
    XVSETALLNEZ_D = auto()
    XVINSGR2VR_W = auto()
    XVINSGR2VR_D = auto()
    XVPICKVE2GR_W = auto()
    XVPICKVE2GR_D = auto()
    XVPICKVE2GR_WU = auto()
    XVPICKVE2GR_DU = auto()
    XVREPLGR2VR_B = auto()
    XVREPLGR2VR_H = auto()
    XVREPLGR2VR_W = auto()
    XVREPLGR2VR_D = auto()
    XVREPLVE_B = auto()
    XVREPLVE_H = auto()
    XVREPLVE_W = auto()
    XVREPLVE_D = auto()
    XVREPL128VEI_B = auto()
    XVREPL128VEI_H = auto()
    XVREPL128VEI_W = auto()
    XVREPL128VEI_D = auto()
    XVREPLVE0_B = auto()
    XVREPLVE0_H = auto()
    XVREPLVE0_W = auto()
    XVREPLVE0_D = auto()
    XVREPLVE0_Q = auto()
    XVINSVE0_W = auto()
    XVINSVE0_D = auto()
    XVPICKVE_W = auto()
    XVPICKVE_D = auto()
    XVBSLL_V = auto()
    XVBSRL_V = auto()
    XVPACKEV_B = auto()
    XVPACKEV_H = auto()
    XVPACKEV_W = auto()
    XVPACKEV_D = auto()
    XVPACKOD_B = auto()
    XVPACKOD_H = auto()
    XVPACKOD_W = auto()
    XVPACKOD_D = auto()
    XVPICKEV_B = auto()
    XVPICKEV_H = auto()
    XVPICKEV_W = auto()
    XVPICKEV_D = auto()
    XVPICKOD_B = auto()
    XVPICKOD_H = auto()
    XVPICKOD_W = auto()
    XVPICKOD_D = auto()
    XVILVL_B = auto()
    XVILVL_H = auto()
    XVILVL_W = auto()
    XVILVL_D = auto()
    XVILVH_B = auto()
    XVILVH_H = auto()
    XVILVH_W = auto()
    XVILVH_D = auto()
    XVSHUF_B = auto()
    XVSHUF_H = auto()
    XVSHUF_W = auto()
    XVSHUF_D = auto()
    XVPERM_W = auto()
    XVSHUF4I_B = auto()
    XVSHUF4I_H = auto()
    XVSHUF4I_W = auto()
    XVSHUF4I_D = auto()
    XVPERMI_W = auto()
    XVPERMI_D = auto()
    XVPERMI_Q = auto()
    XVEXTRINS_D = auto()
    XVEXTRINS_W = auto()
    XVEXTRINS_H = auto()
    XVEXTRINS_B = auto()
    XVLD = auto()
    XVST = auto()
    XVLDX = auto()
    XVSTX = auto()
    XVLDREPL_D = auto()
    XVLDREPL_W = auto()
    XVLDREPL_H = auto()
    XVLDREPL_B = auto()
    XVSTELM_D = auto()
    XVSTELM_W = auto()
    XVSTELM_H = auto()
    XVSTELM_B = auto()

class EncodingFormat(Enum):
    C_OFFS21 = auto()
    CF = auto()
    CFF_FCOND = auto()
    COP_R_I = auto()
    CR = auto()
    CV = auto()
    EMPTY = auto()
    FC = auto()
    FCSRD_R = auto()
    FF = auto()
    FFF = auto()
    FFFC = auto()
    FFFF = auto()
    FR = auto()
    FR_I12 = auto()
    FRR = auto()
    HINT_R_I12 = auto()
    HINT_RR = auto()
    I15 = auto()
    I_RR = auto()
    J_I = auto()
    OFFS26 = auto()
    R_CSR = auto()
    R_FCSRS = auto()
    R_I20 = auto()
    R_OFFS21 = auto()
    RC = auto()
    RF = auto()
    RR = auto()
    RR_2BD = auto()
    RR_2BW = auto()
    RR_CSR = auto()
    RR_I12 = auto()
    RR_I14S2 = auto()
    RR_I16 = auto()
    RR_I16S2 = auto()
    RR_JK = auto()
    RR_OFFS16 = auto()
    RR_UI12 = auto()
    RR_UI5 = auto()
    RR_UI6 = auto()
    RR_UI8 = auto()
    RRR = auto()
    RRR_SA2 = auto()
    RRR_SA2P1 = auto()
    RRR_SA3 = auto()
    RV_UI1 = auto()
    RV_UI2 = auto()
    RV_UI3 = auto()
    RV_UI4 = auto()
    V_I13 = auto()
    VR = auto()
    VR_I10 = auto()
    VR_I11 = auto()
    VR_I12 = auto()
    VR_I8I1 = auto()
    VR_I8I2 = auto()
    VR_I8I2X = auto()
    VR_I8I3 = auto()
    VR_I8I3X = auto()
    VR_I8I4 = auto()
    VR_I8I4X = auto()
    VR_I8I5X = auto()
    VR_I9 = auto()
    VR_UI1 = auto()
    VR_UI2 = auto()
    VR_UI3 = auto()
    VR_UI4 = auto()
    VRR = auto()
    VV = auto()
    VV_I5 = auto()
    VV_UI1 = auto()
    VV_UI2 = auto()
    VV_UI3 = auto()
    VV_UI4 = auto()
    VV_UI5 = auto()
    VV_UI6 = auto()
    VV_UI7 = auto()
    VV_UI8 = auto()
    VVR = auto()
    VVV = auto()
    VVV_FCOND = auto()
    VVVV = auto()

memory_instructions = set([
    Opcode.LDDIR,
    Opcode.CACOP,

    # Fixed point load/store instruction
    Opcode.LD_B,
    Opcode.LD_H,
    Opcode.LD_W,
    Opcode.LD_D,
    Opcode.ST_B,
    Opcode.ST_H,
    Opcode.ST_W,
    Opcode.ST_D,
    Opcode.LD_BU,
    Opcode.LD_HU,
    Opcode.LD_WU,
    Opcode.LDX_B,
    Opcode.LDX_H,
    Opcode.LDX_W,
    Opcode.LDX_D,
    Opcode.STX_B,
    Opcode.STX_H,
    Opcode.STX_W,
    Opcode.STX_D,
    Opcode.LDX_BU,
    Opcode.LDX_HU,
    Opcode.LDX_WU,
    Opcode.PRELD,
    Opcode.PRELDX,
    Opcode.DBAR,
    Opcode.IBAR,
    Opcode.LDPTR_W,
    Opcode.STPTR_W,
    Opcode.LDPTR_D,
    Opcode.STPTR_D,
    Opcode.LDGT_B,
    Opcode.LDGT_H,
    Opcode.LDGT_W,
    Opcode.LDGT_D,
    Opcode.LDLE_B,
    Opcode.LDLE_H,
    Opcode.LDLE_W,
    Opcode.LDLE_D,
    Opcode.STGT_B,
    Opcode.STGT_H,
    Opcode.STGT_W,
    Opcode.STGT_D,
    Opcode.STLE_B,
    Opcode.STLE_H,
    Opcode.STLE_W,
    Opcode.STLE_D,

    Opcode.LDPTE,

    # Fixed point atomic instruction
    Opcode.LL_W,
    Opcode.SC_W,
    Opcode.LL_D,
    Opcode.SC_D,
    Opcode.AMSWAP_W,
    Opcode.AMSWAP_D,
    Opcode.AMADD_W,
    Opcode.AMADD_D,
    Opcode.AMAND_W,
    Opcode.AMAND_D,
    Opcode.AMOR_W,
    Opcode.AMOR_D,
    Opcode.AMXOR_W,
    Opcode.AMXOR_D,
    Opcode.AMMAX_W,
    Opcode.AMMAX_D,
    Opcode.AMMIN_W,
    Opcode.AMMIN_D,
    Opcode.AMMAX_WU,
    Opcode.AMMAX_DU,
    Opcode.AMMIN_WU,
    Opcode.AMMIN_DU,
    Opcode.AMSWAP_DB_W,
    Opcode.AMSWAP_DB_D,
    Opcode.AMADD_DB_W,
    Opcode.AMADD_DB_D,
    Opcode.AMAND_DB_W,
    Opcode.AMAND_DB_D,
    Opcode.AMOR_DB_W,
    Opcode.AMOR_DB_D,
    Opcode.AMXOR_DB_W,
    Opcode.AMXOR_DB_D,
    Opcode.AMMAX_DB_W,
    Opcode.AMMAX_DB_D,
    Opcode.AMMIN_DB_W,
    Opcode.AMMIN_DB_D,
    Opcode.AMMAX_DB_WU,
    Opcode.AMMAX_DB_DU,
    Opcode.AMMIN_DB_WU,
    Opcode.AMMIN_DB_DU,

    # Floating point load/store instruction
    Opcode.FLD_S,
    Opcode.FST_S,
    Opcode.FLD_D,
    Opcode.FST_D,
    Opcode.FLDX_S,
    Opcode.FLDX_D,
    Opcode.FSTX_S,
    Opcode.FSTX_D,
    Opcode.FLDGT_S,
    Opcode.FLDGT_D,
    Opcode.FLDLE_S,
    Opcode.FLDLE_D,
    Opcode.FSTGT_S,
    Opcode.FSTGT_D,
    Opcode.FSTLE_S,
    Opcode.FSTLE_D,

    # LSX load/store
    Opcode.VLD,
    Opcode.VST,
    Opcode.VLDX,
    Opcode.VSTX,
    Opcode.VLDREPL_D,
    Opcode.VLDREPL_W,
    Opcode.VLDREPL_H,
    Opcode.VLDREPL_B,
    Opcode.VSTELM_D,
    Opcode.VSTELM_W,
    Opcode.VSTELM_H,
    Opcode.VSTELM_B,

    # LASX load/store
    Opcode.XVLD,
    Opcode.XVST,
    Opcode.XVLDX,
    Opcode.XVSTX,
    Opcode.XVLDREPL_D,
    Opcode.XVLDREPL_W,
    Opcode.XVLDREPL_H,
    Opcode.XVLDREPL_B,
    Opcode.XVSTELM_D,
    Opcode.XVSTELM_W,
    Opcode.XVSTELM_H,
    Opcode.XVSTELM_B
])

@dataclass
class InstructionDef:
    name: str
    opcode_enum: Opcode
    opcode: int
    mask: int
    format: EncodingFormat

@dataclass
class Instruction:
    instruction_def: InstructionDef
    operands: List

class LoongArchISA:
    def __init__(self):
        self.instruction_defs: List[InstructionDef] = []
        self._initialize_instructions()

    def _extract_field(self, encoded: int, start_bit: int, width: int) -> int:
        """Extract field from encoded instruction"""
        mask = (1 << width) - 1
        return (encoded >> start_bit) & mask


    def _sign_extend(self, value: int, bits: int) -> int:
        """Sign extend immediates"""
        if value & (1 << (bits - 1)):
            return value | (~0 << bits)
        return value

    def _insert_field(self, encoded: int, value: int, start_bit: int, width: int) -> int:
        """Insert field into encoded instruction"""
        mask = (1 << width) - 1
        encoded &= ~(mask << start_bit)
        return encoded | ((value & mask) << start_bit)

    def _initialize_instructions(self):
        """Auto-generated instruction definitions"""

        # C_OFFS21 format instructions
        self._add_instruction("bceqz", Opcode.BCEQZ, 0x48000000, 0xFC000300, EncodingFormat.C_OFFS21)
        self._add_instruction("bcnez", Opcode.BCNEZ, 0x48000100, 0xFC000300, EncodingFormat.C_OFFS21)

        # CF format instructions
        self._add_instruction("movfr2cf", Opcode.MOVFR2CF, 0x0114D000, 0xFFFFFC18, EncodingFormat.CF)

        # CFF_FCOND format instructions
        self._add_instruction("fcmp_cond_s", Opcode.FCMP_COND_S, 0x0C100000, 0xFFF00018, EncodingFormat.CFF_FCOND)
        self._add_instruction("fcmp_cond_d", Opcode.FCMP_COND_D, 0x0C200000, 0xFFF00018, EncodingFormat.CFF_FCOND)

        # COP_R_I format instructions
        self._add_instruction("cacop", Opcode.CACOP, 0x06000000, 0xFFC00000, EncodingFormat.COP_R_I)

        # CR format instructions
        self._add_instruction("movgr2cf", Opcode.MOVGR2CF, 0x0114D800, 0xFFFFFC18, EncodingFormat.CR)

        # CV format instructions
        self._add_instruction("vseteqz_v", Opcode.VSETEQZ_V, 0x729C9800, 0xFFFFFC18, EncodingFormat.CV)
        self._add_instruction("vsetnez_v", Opcode.VSETNEZ_V, 0x729C9C00, 0xFFFFFC18, EncodingFormat.CV)
        self._add_instruction("vsetanyeqz_b", Opcode.VSETANYEQZ_B, 0x729CA000, 0xFFFFFC18, EncodingFormat.CV)
        self._add_instruction("vsetanyeqz_h", Opcode.VSETANYEQZ_H, 0x729CA400, 0xFFFFFC18, EncodingFormat.CV)
        self._add_instruction("vsetanyeqz_w", Opcode.VSETANYEQZ_W, 0x729CA800, 0xFFFFFC18, EncodingFormat.CV)
        self._add_instruction("vsetanyeqz_d", Opcode.VSETANYEQZ_D, 0x729CAC00, 0xFFFFFC18, EncodingFormat.CV)
        self._add_instruction("vsetallnez_b", Opcode.VSETALLNEZ_B, 0x729CB000, 0xFFFFFC18, EncodingFormat.CV)
        self._add_instruction("vsetallnez_h", Opcode.VSETALLNEZ_H, 0x729CB400, 0xFFFFFC18, EncodingFormat.CV)
        self._add_instruction("vsetallnez_w", Opcode.VSETALLNEZ_W, 0x729CB800, 0xFFFFFC18, EncodingFormat.CV)
        self._add_instruction("vsetallnez_d", Opcode.VSETALLNEZ_D, 0x729CBC00, 0xFFFFFC18, EncodingFormat.CV)
        self._add_instruction("xvseteqz_v", Opcode.XVSETEQZ_V, 0x769C9800, 0xFFFFFC18, EncodingFormat.CV)
        self._add_instruction("xvsetnez_v", Opcode.XVSETNEZ_V, 0x769C9C00, 0xFFFFFC18, EncodingFormat.CV)
        self._add_instruction("xvsetanyeqz_b", Opcode.XVSETANYEQZ_B, 0x769CA000, 0xFFFFFC18, EncodingFormat.CV)
        self._add_instruction("xvsetanyeqz_h", Opcode.XVSETANYEQZ_H, 0x769CA400, 0xFFFFFC18, EncodingFormat.CV)
        self._add_instruction("xvsetanyeqz_w", Opcode.XVSETANYEQZ_W, 0x769CA800, 0xFFFFFC18, EncodingFormat.CV)
        self._add_instruction("xvsetanyeqz_d", Opcode.XVSETANYEQZ_D, 0x769CAC00, 0xFFFFFC18, EncodingFormat.CV)
        self._add_instruction("xvsetallnez_b", Opcode.XVSETALLNEZ_B, 0x769CB000, 0xFFFFFC18, EncodingFormat.CV)
        self._add_instruction("xvsetallnez_h", Opcode.XVSETALLNEZ_H, 0x769CB400, 0xFFFFFC18, EncodingFormat.CV)
        self._add_instruction("xvsetallnez_w", Opcode.XVSETALLNEZ_W, 0x769CB800, 0xFFFFFC18, EncodingFormat.CV)
        self._add_instruction("xvsetallnez_d", Opcode.XVSETALLNEZ_D, 0x769CBC00, 0xFFFFFC18, EncodingFormat.CV)

        # EMPTY format instructions
        self._add_instruction("tlbsrch", Opcode.TLBSRCH, 0x06482800, 0xFFFFFFFF, EncodingFormat.EMPTY)
        self._add_instruction("tlbrd", Opcode.TLBRD, 0x06482C00, 0xFFFFFFFF, EncodingFormat.EMPTY)
        self._add_instruction("tlbwr", Opcode.TLBWR, 0x06483000, 0xFFFFFFFF, EncodingFormat.EMPTY)
        self._add_instruction("tlbfill", Opcode.TLBFILL, 0x06483400, 0xFFFFFFFF, EncodingFormat.EMPTY)
        self._add_instruction("tlbclr", Opcode.TLBCLR, 0x06482000, 0xFFFFFFFF, EncodingFormat.EMPTY)
        self._add_instruction("tlbflush", Opcode.TLBFLUSH, 0x06482400, 0xFFFFFFFF, EncodingFormat.EMPTY)
        self._add_instruction("ertn", Opcode.ERTN, 0x06483800, 0xFFFFFFFF, EncodingFormat.EMPTY)

        # FC format instructions
        self._add_instruction("movcf2fr", Opcode.MOVCF2FR, 0x0114D400, 0xFFFFFF00, EncodingFormat.FC)

        # FCSRD_R format instructions
        self._add_instruction("movgr2fcsr", Opcode.MOVGR2FCSR, 0x0114C000, 0xFFFFFC00, EncodingFormat.FCSRD_R)

        # FF format instructions
        self._add_instruction("fabs_s", Opcode.FABS_S, 0x01140400, 0xFFFFFC00, EncodingFormat.FF)
        self._add_instruction("fabs_d", Opcode.FABS_D, 0x01140800, 0xFFFFFC00, EncodingFormat.FF)
        self._add_instruction("fneg_s", Opcode.FNEG_S, 0x01141400, 0xFFFFFC00, EncodingFormat.FF)
        self._add_instruction("fneg_d", Opcode.FNEG_D, 0x01141800, 0xFFFFFC00, EncodingFormat.FF)
        self._add_instruction("fsqrt_s", Opcode.FSQRT_S, 0x01144400, 0xFFFFFC00, EncodingFormat.FF)
        self._add_instruction("fsqrt_d", Opcode.FSQRT_D, 0x01144800, 0xFFFFFC00, EncodingFormat.FF)
        self._add_instruction("frecip_s", Opcode.FRECIP_S, 0x01145400, 0xFFFFFC00, EncodingFormat.FF)
        self._add_instruction("frecip_d", Opcode.FRECIP_D, 0x01145800, 0xFFFFFC00, EncodingFormat.FF)
        self._add_instruction("frsqrt_s", Opcode.FRSQRT_S, 0x01146400, 0xFFFFFC00, EncodingFormat.FF)
        self._add_instruction("frsqrt_d", Opcode.FRSQRT_D, 0x01146800, 0xFFFFFC00, EncodingFormat.FF)
        self._add_instruction("flogb_s", Opcode.FLOGB_S, 0x01142400, 0xFFFFFC00, EncodingFormat.FF)
        self._add_instruction("flogb_d", Opcode.FLOGB_D, 0x01142800, 0xFFFFFC00, EncodingFormat.FF)
        self._add_instruction("fclass_s", Opcode.FCLASS_S, 0x01143400, 0xFFFFFC00, EncodingFormat.FF)
        self._add_instruction("fclass_d", Opcode.FCLASS_D, 0x01143800, 0xFFFFFC00, EncodingFormat.FF)
        self._add_instruction("fcvt_s_d", Opcode.FCVT_S_D, 0x01191800, 0xFFFFFC00, EncodingFormat.FF)
        self._add_instruction("fcvt_d_s", Opcode.FCVT_D_S, 0x01192400, 0xFFFFFC00, EncodingFormat.FF)
        self._add_instruction("ftintrm_w_s", Opcode.FTINTRM_W_S, 0x011A0400, 0xFFFFFC00, EncodingFormat.FF)
        self._add_instruction("ftintrm_w_d", Opcode.FTINTRM_W_D, 0x011A0800, 0xFFFFFC00, EncodingFormat.FF)
        self._add_instruction("ftintrm_l_s", Opcode.FTINTRM_L_S, 0x011A2400, 0xFFFFFC00, EncodingFormat.FF)
        self._add_instruction("ftintrm_l_d", Opcode.FTINTRM_L_D, 0x011A2800, 0xFFFFFC00, EncodingFormat.FF)
        self._add_instruction("ftintrp_w_s", Opcode.FTINTRP_W_S, 0x011A4400, 0xFFFFFC00, EncodingFormat.FF)
        self._add_instruction("ftintrp_w_d", Opcode.FTINTRP_W_D, 0x011A4800, 0xFFFFFC00, EncodingFormat.FF)
        self._add_instruction("ftintrp_l_s", Opcode.FTINTRP_L_S, 0x011A6400, 0xFFFFFC00, EncodingFormat.FF)
        self._add_instruction("ftintrp_l_d", Opcode.FTINTRP_L_D, 0x011A6800, 0xFFFFFC00, EncodingFormat.FF)
        self._add_instruction("ftintrz_w_s", Opcode.FTINTRZ_W_S, 0x011A8400, 0xFFFFFC00, EncodingFormat.FF)
        self._add_instruction("ftintrz_w_d", Opcode.FTINTRZ_W_D, 0x011A8800, 0xFFFFFC00, EncodingFormat.FF)
        self._add_instruction("ftintrz_l_s", Opcode.FTINTRZ_L_S, 0x011AA400, 0xFFFFFC00, EncodingFormat.FF)
        self._add_instruction("ftintrz_l_d", Opcode.FTINTRZ_L_D, 0x011AA800, 0xFFFFFC00, EncodingFormat.FF)
        self._add_instruction("ftintrne_w_s", Opcode.FTINTRNE_W_S, 0x011AC400, 0xFFFFFC00, EncodingFormat.FF)
        self._add_instruction("ftintrne_w_d", Opcode.FTINTRNE_W_D, 0x011AC800, 0xFFFFFC00, EncodingFormat.FF)
        self._add_instruction("ftintrne_l_s", Opcode.FTINTRNE_L_S, 0x011AE400, 0xFFFFFC00, EncodingFormat.FF)
        self._add_instruction("ftintrne_l_d", Opcode.FTINTRNE_L_D, 0x011AE800, 0xFFFFFC00, EncodingFormat.FF)
        self._add_instruction("ftint_w_s", Opcode.FTINT_W_S, 0x011B0400, 0xFFFFFC00, EncodingFormat.FF)
        self._add_instruction("ftint_w_d", Opcode.FTINT_W_D, 0x011B0800, 0xFFFFFC00, EncodingFormat.FF)
        self._add_instruction("ftint_l_s", Opcode.FTINT_L_S, 0x011B2400, 0xFFFFFC00, EncodingFormat.FF)
        self._add_instruction("ftint_l_d", Opcode.FTINT_L_D, 0x011B2800, 0xFFFFFC00, EncodingFormat.FF)
        self._add_instruction("ffint_s_w", Opcode.FFINT_S_W, 0x011D1000, 0xFFFFFC00, EncodingFormat.FF)
        self._add_instruction("ffint_s_l", Opcode.FFINT_S_L, 0x011D1800, 0xFFFFFC00, EncodingFormat.FF)
        self._add_instruction("ffint_d_w", Opcode.FFINT_D_W, 0x011D2000, 0xFFFFFC00, EncodingFormat.FF)
        self._add_instruction("ffint_d_l", Opcode.FFINT_D_L, 0x011D2800, 0xFFFFFC00, EncodingFormat.FF)
        self._add_instruction("frint_s", Opcode.FRINT_S, 0x011E4400, 0xFFFFFC00, EncodingFormat.FF)
        self._add_instruction("frint_d", Opcode.FRINT_D, 0x011E4800, 0xFFFFFC00, EncodingFormat.FF)
        self._add_instruction("fmov_s", Opcode.FMOV_S, 0x01149400, 0xFFFFFC00, EncodingFormat.FF)
        self._add_instruction("fmov_d", Opcode.FMOV_D, 0x01149800, 0xFFFFFC00, EncodingFormat.FF)

        # FFF format instructions
        self._add_instruction("fadd_s", Opcode.FADD_S, 0x01008000, 0xFFFF8000, EncodingFormat.FFF)
        self._add_instruction("fadd_d", Opcode.FADD_D, 0x01010000, 0xFFFF8000, EncodingFormat.FFF)
        self._add_instruction("fsub_s", Opcode.FSUB_S, 0x01028000, 0xFFFF8000, EncodingFormat.FFF)
        self._add_instruction("fsub_d", Opcode.FSUB_D, 0x01030000, 0xFFFF8000, EncodingFormat.FFF)
        self._add_instruction("fmul_s", Opcode.FMUL_S, 0x01048000, 0xFFFF8000, EncodingFormat.FFF)
        self._add_instruction("fmul_d", Opcode.FMUL_D, 0x01050000, 0xFFFF8000, EncodingFormat.FFF)
        self._add_instruction("fdiv_s", Opcode.FDIV_S, 0x01068000, 0xFFFF8000, EncodingFormat.FFF)
        self._add_instruction("fdiv_d", Opcode.FDIV_D, 0x01070000, 0xFFFF8000, EncodingFormat.FFF)
        self._add_instruction("fmax_s", Opcode.FMAX_S, 0x01088000, 0xFFFF8000, EncodingFormat.FFF)
        self._add_instruction("fmax_d", Opcode.FMAX_D, 0x01090000, 0xFFFF8000, EncodingFormat.FFF)
        self._add_instruction("fmin_s", Opcode.FMIN_S, 0x010A8000, 0xFFFF8000, EncodingFormat.FFF)
        self._add_instruction("fmin_d", Opcode.FMIN_D, 0x010B0000, 0xFFFF8000, EncodingFormat.FFF)
        self._add_instruction("fmaxa_s", Opcode.FMAXA_S, 0x010C8000, 0xFFFF8000, EncodingFormat.FFF)
        self._add_instruction("fmaxa_d", Opcode.FMAXA_D, 0x010D0000, 0xFFFF8000, EncodingFormat.FFF)
        self._add_instruction("fmina_s", Opcode.FMINA_S, 0x010E8000, 0xFFFF8000, EncodingFormat.FFF)
        self._add_instruction("fmina_d", Opcode.FMINA_D, 0x010F0000, 0xFFFF8000, EncodingFormat.FFF)
        self._add_instruction("fscaleb_s", Opcode.FSCALEB_S, 0x01108000, 0xFFFF8000, EncodingFormat.FFF)
        self._add_instruction("fscaleb_d", Opcode.FSCALEB_D, 0x01110000, 0xFFFF8000, EncodingFormat.FFF)
        self._add_instruction("fcopysign_s", Opcode.FCOPYSIGN_S, 0x01128000, 0xFFFF8000, EncodingFormat.FFF)
        self._add_instruction("fcopysign_d", Opcode.FCOPYSIGN_D, 0x01130000, 0xFFFF8000, EncodingFormat.FFF)

        # FFFC format instructions
        self._add_instruction("fsel", Opcode.FSEL, 0x0D000000, 0xFFFC0000, EncodingFormat.FFFC)

        # FFFF format instructions
        self._add_instruction("fmadd_s", Opcode.FMADD_S, 0x08100000, 0xFFF00000, EncodingFormat.FFFF)
        self._add_instruction("fmadd_d", Opcode.FMADD_D, 0x08200000, 0xFFF00000, EncodingFormat.FFFF)
        self._add_instruction("fmsub_s", Opcode.FMSUB_S, 0x08500000, 0xFFF00000, EncodingFormat.FFFF)
        self._add_instruction("fmsub_d", Opcode.FMSUB_D, 0x08600000, 0xFFF00000, EncodingFormat.FFFF)
        self._add_instruction("fnmadd_s", Opcode.FNMADD_S, 0x08900000, 0xFFF00000, EncodingFormat.FFFF)
        self._add_instruction("fnmadd_d", Opcode.FNMADD_D, 0x08A00000, 0xFFF00000, EncodingFormat.FFFF)
        self._add_instruction("fnmsub_s", Opcode.FNMSUB_S, 0x08D00000, 0xFFF00000, EncodingFormat.FFFF)
        self._add_instruction("fnmsub_d", Opcode.FNMSUB_D, 0x08E00000, 0xFFF00000, EncodingFormat.FFFF)

        # FR format instructions
        self._add_instruction("movgr2fr_w", Opcode.MOVGR2FR_W, 0x0114A400, 0xFFFFFC00, EncodingFormat.FR)
        self._add_instruction("movgr2fr_d", Opcode.MOVGR2FR_D, 0x0114A800, 0xFFFFFC00, EncodingFormat.FR)
        self._add_instruction("movgr2frh_w", Opcode.MOVGR2FRH_W, 0x0114AC00, 0xFFFFFC00, EncodingFormat.FR)

        # FR_I12 format instructions
        self._add_instruction("fld_s", Opcode.FLD_S, 0x2B000000, 0xFFC00000, EncodingFormat.FR_I12)
        self._add_instruction("fst_s", Opcode.FST_S, 0x2B400000, 0xFFC00000, EncodingFormat.FR_I12)
        self._add_instruction("fld_d", Opcode.FLD_D, 0x2B800000, 0xFFC00000, EncodingFormat.FR_I12)
        self._add_instruction("fst_d", Opcode.FST_D, 0x2BC00000, 0xFFC00000, EncodingFormat.FR_I12)

        # FRR format instructions
        self._add_instruction("fldx_s", Opcode.FLDX_S, 0x38300000, 0xFFFF8000, EncodingFormat.FRR)
        self._add_instruction("fldx_d", Opcode.FLDX_D, 0x38340000, 0xFFFF8000, EncodingFormat.FRR)
        self._add_instruction("fstx_s", Opcode.FSTX_S, 0x38380000, 0xFFFF8000, EncodingFormat.FRR)
        self._add_instruction("fstx_d", Opcode.FSTX_D, 0x383C0000, 0xFFFF8000, EncodingFormat.FRR)
        self._add_instruction("fldgt_s", Opcode.FLDGT_S, 0x38740000, 0xFFFF8000, EncodingFormat.FRR)
        self._add_instruction("fldgt_d", Opcode.FLDGT_D, 0x38748000, 0xFFFF8000, EncodingFormat.FRR)
        self._add_instruction("fldle_s", Opcode.FLDLE_S, 0x38750000, 0xFFFF8000, EncodingFormat.FRR)
        self._add_instruction("fldle_d", Opcode.FLDLE_D, 0x38758000, 0xFFFF8000, EncodingFormat.FRR)
        self._add_instruction("fstgt_s", Opcode.FSTGT_S, 0x38760000, 0xFFFF8000, EncodingFormat.FRR)
        self._add_instruction("fstgt_d", Opcode.FSTGT_D, 0x38768000, 0xFFFF8000, EncodingFormat.FRR)
        self._add_instruction("fstle_s", Opcode.FSTLE_S, 0x38770000, 0xFFFF8000, EncodingFormat.FRR)
        self._add_instruction("fstle_d", Opcode.FSTLE_D, 0x38778000, 0xFFFF8000, EncodingFormat.FRR)

        # HINT_R_I12 format instructions
        self._add_instruction("preld", Opcode.PRELD, 0x2AC00000, 0xFFC00000, EncodingFormat.HINT_R_I12)

        # HINT_RR format instructions
        self._add_instruction("preldx", Opcode.PRELDX, 0x382C0000, 0xFFFF8000, EncodingFormat.HINT_RR)

        # I15 format instructions
        self._add_instruction("dbar", Opcode.DBAR, 0x38720000, 0xFFFF8000, EncodingFormat.I15)
        self._add_instruction("ibar", Opcode.IBAR, 0x38728000, 0xFFFF8000, EncodingFormat.I15)
        self._add_instruction("break", Opcode.BREAK, 0x002A0000, 0xFFFF8000, EncodingFormat.I15)
        self._add_instruction("syscall", Opcode.SYSCALL, 0x002B0000, 0xFFFF8000, EncodingFormat.I15)
        self._add_instruction("idle", Opcode.IDLE, 0x06488000, 0xFFFF8000, EncodingFormat.I15)
        self._add_instruction("dbcl", Opcode.DBCL, 0x002A8000, 0xFFFF8000, EncodingFormat.I15)

        # I_RR format instructions
        self._add_instruction("invtlb", Opcode.INVTLB, 0x06498000, 0xFFFF8000, EncodingFormat.I_RR)

        # J_I format instructions
        self._add_instruction("ldpte", Opcode.LDPTE, 0x06440000, 0xFFFC001F, EncodingFormat.J_I)

        # OFFS26 format instructions
        self._add_instruction("b", Opcode.B, 0x50000000, 0xFC000000, EncodingFormat.OFFS26)
        self._add_instruction("bl", Opcode.BL, 0x54000000, 0xFC000000, EncodingFormat.OFFS26)

        # R_CSR format instructions
        self._add_instruction("csrrd", Opcode.CSRRD, 0x04000000, 0xFF0003E0, EncodingFormat.R_CSR)
        self._add_instruction("csrwr", Opcode.CSRWR, 0x04000020, 0xFF0003E0, EncodingFormat.R_CSR)

        # R_FCSRS format instructions
        self._add_instruction("movfcsr2gr", Opcode.MOVFCSR2GR, 0x0114C800, 0xFFFFFC00, EncodingFormat.R_FCSRS)

        # R_I20 format instructions
        self._add_instruction("lu12i_w", Opcode.LU12I_W, 0x14000000, 0xFE000000, EncodingFormat.R_I20)
        self._add_instruction("lu32i_d", Opcode.LU32I_D, 0x16000000, 0xFE000000, EncodingFormat.R_I20)
        self._add_instruction("pcaddi", Opcode.PCADDI, 0x18000000, 0xFE000000, EncodingFormat.R_I20)
        self._add_instruction("pcalau12i", Opcode.PCALAU12I, 0x1A000000, 0xFE000000, EncodingFormat.R_I20)
        self._add_instruction("pcaddu12i", Opcode.PCADDU12I, 0x1C000000, 0xFE000000, EncodingFormat.R_I20)
        self._add_instruction("pcaddu18i", Opcode.PCADDU18I, 0x1E000000, 0xFE000000, EncodingFormat.R_I20)

        # R_OFFS21 format instructions
        self._add_instruction("beqz", Opcode.BEQZ, 0x40000000, 0xFC000000, EncodingFormat.R_OFFS21)
        self._add_instruction("bnez", Opcode.BNEZ, 0x44000000, 0xFC000000, EncodingFormat.R_OFFS21)

        # RC format instructions
        self._add_instruction("movcf2gr", Opcode.MOVCF2GR, 0x0114DC00, 0xFFFFFF00, EncodingFormat.RC)

        # RF format instructions
        self._add_instruction("movfr2gr_s", Opcode.MOVFR2GR_S, 0x0114B400, 0xFFFFFC00, EncodingFormat.RF)
        self._add_instruction("movfr2gr_d", Opcode.MOVFR2GR_D, 0x0114B800, 0xFFFFFC00, EncodingFormat.RF)
        self._add_instruction("movfrh2gr_s", Opcode.MOVFRH2GR_S, 0x0114BC00, 0xFFFFFC00, EncodingFormat.RF)

        # RR format instructions
        self._add_instruction("ext_w_h", Opcode.EXT_W_H, 0x00005800, 0xFFFFFC00, EncodingFormat.RR)
        self._add_instruction("ext_w_b", Opcode.EXT_W_B, 0x00005C00, 0xFFFFFC00, EncodingFormat.RR)
        self._add_instruction("clo_w", Opcode.CLO_W, 0x00001000, 0xFFFFFC00, EncodingFormat.RR)
        self._add_instruction("clz_w", Opcode.CLZ_W, 0x00001400, 0xFFFFFC00, EncodingFormat.RR)
        self._add_instruction("cto_w", Opcode.CTO_W, 0x00001800, 0xFFFFFC00, EncodingFormat.RR)
        self._add_instruction("ctz_w", Opcode.CTZ_W, 0x00001C00, 0xFFFFFC00, EncodingFormat.RR)
        self._add_instruction("clo_d", Opcode.CLO_D, 0x00002000, 0xFFFFFC00, EncodingFormat.RR)
        self._add_instruction("clz_d", Opcode.CLZ_D, 0x00002400, 0xFFFFFC00, EncodingFormat.RR)
        self._add_instruction("cto_d", Opcode.CTO_D, 0x00002800, 0xFFFFFC00, EncodingFormat.RR)
        self._add_instruction("ctz_d", Opcode.CTZ_D, 0x00002C00, 0xFFFFFC00, EncodingFormat.RR)
        self._add_instruction("revb_2h", Opcode.REVB_2H, 0x00003000, 0xFFFFFC00, EncodingFormat.RR)
        self._add_instruction("revb_4h", Opcode.REVB_4H, 0x00003400, 0xFFFFFC00, EncodingFormat.RR)
        self._add_instruction("revb_2w", Opcode.REVB_2W, 0x00003800, 0xFFFFFC00, EncodingFormat.RR)
        self._add_instruction("revb_d", Opcode.REVB_D, 0x00003C00, 0xFFFFFC00, EncodingFormat.RR)
        self._add_instruction("revh_2w", Opcode.REVH_2W, 0x00004000, 0xFFFFFC00, EncodingFormat.RR)
        self._add_instruction("revh_d", Opcode.REVH_D, 0x00004400, 0xFFFFFC00, EncodingFormat.RR)
        self._add_instruction("bitrev_4b", Opcode.BITREV_4B, 0x00004800, 0xFFFFFC00, EncodingFormat.RR)
        self._add_instruction("bitrev_8b", Opcode.BITREV_8B, 0x00004C00, 0xFFFFFC00, EncodingFormat.RR)
        self._add_instruction("bitrev_w", Opcode.BITREV_W, 0x00005000, 0xFFFFFC00, EncodingFormat.RR)
        self._add_instruction("bitrev_d", Opcode.BITREV_D, 0x00005400, 0xFFFFFC00, EncodingFormat.RR)
        self._add_instruction("rdtimel_w", Opcode.RDTIMEL_W, 0x00006000, 0xFFFFFC00, EncodingFormat.RR)
        self._add_instruction("rdtimeh_w", Opcode.RDTIMEH_W, 0x00006400, 0xFFFFFC00, EncodingFormat.RR)
        self._add_instruction("rdtime_d", Opcode.RDTIME_D, 0x00006800, 0xFFFFFC00, EncodingFormat.RR)
        self._add_instruction("cpucfg", Opcode.CPUCFG, 0x00006C00, 0xFFFFFC00, EncodingFormat.RR)
        self._add_instruction("iocsrrd_b", Opcode.IOCSRRD_B, 0x06480000, 0xFFFFFC00, EncodingFormat.RR)
        self._add_instruction("iocsrrd_h", Opcode.IOCSRRD_H, 0x06480400, 0xFFFFFC00, EncodingFormat.RR)
        self._add_instruction("iocsrrd_w", Opcode.IOCSRRD_W, 0x06480800, 0xFFFFFC00, EncodingFormat.RR)
        self._add_instruction("iocsrrd_d", Opcode.IOCSRRD_D, 0x06480C00, 0xFFFFFC00, EncodingFormat.RR)
        self._add_instruction("iocsrwr_b", Opcode.IOCSRWR_B, 0x06481000, 0xFFFFFC00, EncodingFormat.RR)
        self._add_instruction("iocsrwr_h", Opcode.IOCSRWR_H, 0x06481400, 0xFFFFFC00, EncodingFormat.RR)
        self._add_instruction("iocsrwr_w", Opcode.IOCSRWR_W, 0x06481800, 0xFFFFFC00, EncodingFormat.RR)
        self._add_instruction("iocsrwr_d", Opcode.IOCSRWR_D, 0x06481C00, 0xFFFFFC00, EncodingFormat.RR)

        # RR_2BD format instructions
        self._add_instruction("bstrins_d", Opcode.BSTRINS_D, 0x00800000, 0xFFC00000, EncodingFormat.RR_2BD)
        self._add_instruction("bstrpick_d", Opcode.BSTRPICK_D, 0x00C00000, 0xFFC00000, EncodingFormat.RR_2BD)

        # RR_2BW format instructions
        self._add_instruction("bstrins_w", Opcode.BSTRINS_W, 0x00600000, 0xFFE08000, EncodingFormat.RR_2BW)
        self._add_instruction("bstrpick_w", Opcode.BSTRPICK_W, 0x00608000, 0xFFE08000, EncodingFormat.RR_2BW)

        # RR_CSR format instructions
        self._add_instruction("csrxchg", Opcode.CSRXCHG, 0x04000000, 0xFF000000, EncodingFormat.RR_CSR)

        # RR_I12 format instructions
        self._add_instruction("slti", Opcode.SLTI, 0x02000000, 0xFFC00000, EncodingFormat.RR_I12)
        self._add_instruction("sltui", Opcode.SLTUI, 0x02400000, 0xFFC00000, EncodingFormat.RR_I12)
        self._add_instruction("lu52i_d", Opcode.LU52I_D, 0x03000000, 0xFFC00000, EncodingFormat.RR_I12)
        self._add_instruction("addi_w", Opcode.ADDI_W, 0x02800000, 0xFFC00000, EncodingFormat.RR_I12)
        self._add_instruction("addi_d", Opcode.ADDI_D, 0x02C00000, 0xFFC00000, EncodingFormat.RR_I12)
        self._add_instruction("ld_b", Opcode.LD_B, 0x28000000, 0xFFC00000, EncodingFormat.RR_I12)
        self._add_instruction("ld_h", Opcode.LD_H, 0x28400000, 0xFFC00000, EncodingFormat.RR_I12)
        self._add_instruction("ld_w", Opcode.LD_W, 0x28800000, 0xFFC00000, EncodingFormat.RR_I12)
        self._add_instruction("ld_d", Opcode.LD_D, 0x28C00000, 0xFFC00000, EncodingFormat.RR_I12)
        self._add_instruction("st_b", Opcode.ST_B, 0x29000000, 0xFFC00000, EncodingFormat.RR_I12)
        self._add_instruction("st_h", Opcode.ST_H, 0x29400000, 0xFFC00000, EncodingFormat.RR_I12)
        self._add_instruction("st_w", Opcode.ST_W, 0x29800000, 0xFFC00000, EncodingFormat.RR_I12)
        self._add_instruction("st_d", Opcode.ST_D, 0x29C00000, 0xFFC00000, EncodingFormat.RR_I12)
        self._add_instruction("ld_bu", Opcode.LD_BU, 0x2A000000, 0xFFC00000, EncodingFormat.RR_I12)
        self._add_instruction("ld_hu", Opcode.LD_HU, 0x2A400000, 0xFFC00000, EncodingFormat.RR_I12)
        self._add_instruction("ld_wu", Opcode.LD_WU, 0x2A800000, 0xFFC00000, EncodingFormat.RR_I12)

        # RR_I14S2 format instructions
        self._add_instruction("ldptr_w", Opcode.LDPTR_W, 0x24000000, 0xFF000000, EncodingFormat.RR_I14S2)
        self._add_instruction("stptr_w", Opcode.STPTR_W, 0x25000000, 0xFF000000, EncodingFormat.RR_I14S2)
        self._add_instruction("ldptr_d", Opcode.LDPTR_D, 0x26000000, 0xFF000000, EncodingFormat.RR_I14S2)
        self._add_instruction("stptr_d", Opcode.STPTR_D, 0x27000000, 0xFF000000, EncodingFormat.RR_I14S2)
        self._add_instruction("ll_w", Opcode.LL_W, 0x20000000, 0xFF000000, EncodingFormat.RR_I14S2)
        self._add_instruction("sc_w", Opcode.SC_W, 0x21000000, 0xFF000000, EncodingFormat.RR_I14S2)
        self._add_instruction("ll_d", Opcode.LL_D, 0x22000000, 0xFF000000, EncodingFormat.RR_I14S2)
        self._add_instruction("sc_d", Opcode.SC_D, 0x23000000, 0xFF000000, EncodingFormat.RR_I14S2)

        # RR_I16 format instructions
        self._add_instruction("addu16i_d", Opcode.ADDU16I_D, 0x10000000, 0xFC000000, EncodingFormat.RR_I16)

        # RR_I16S2 format instructions
        self._add_instruction("jirl", Opcode.JIRL, 0x4C000000, 0xFC000000, EncodingFormat.RR_I16S2)

        # RR_JK format instructions
        self._add_instruction("asrtle_d", Opcode.ASRTLE_D, 0x00010000, 0xFFFF801F, EncodingFormat.RR_JK)
        self._add_instruction("asrtgt_d", Opcode.ASRTGT_D, 0x00018000, 0xFFFF801F, EncodingFormat.RR_JK)

        # RR_OFFS16 format instructions
        self._add_instruction("beq", Opcode.BEQ, 0x58000000, 0xFC000000, EncodingFormat.RR_OFFS16)
        self._add_instruction("bne", Opcode.BNE, 0x5C000000, 0xFC000000, EncodingFormat.RR_OFFS16)
        self._add_instruction("blt", Opcode.BLT, 0x60000000, 0xFC000000, EncodingFormat.RR_OFFS16)
        self._add_instruction("bge", Opcode.BGE, 0x64000000, 0xFC000000, EncodingFormat.RR_OFFS16)
        self._add_instruction("bltu", Opcode.BLTU, 0x68000000, 0xFC000000, EncodingFormat.RR_OFFS16)
        self._add_instruction("bgeu", Opcode.BGEU, 0x6C000000, 0xFC000000, EncodingFormat.RR_OFFS16)

        # RR_UI12 format instructions
        self._add_instruction("andi", Opcode.ANDI, 0x03400000, 0xFFC00000, EncodingFormat.RR_UI12)
        self._add_instruction("ori", Opcode.ORI, 0x03800000, 0xFFC00000, EncodingFormat.RR_UI12)
        self._add_instruction("xori", Opcode.XORI, 0x03C00000, 0xFFC00000, EncodingFormat.RR_UI12)

        # RR_UI5 format instructions
        self._add_instruction("slli_w", Opcode.SLLI_W, 0x00408000, 0xFFFF8000, EncodingFormat.RR_UI5)
        self._add_instruction("srli_w", Opcode.SRLI_W, 0x00448000, 0xFFFF8000, EncodingFormat.RR_UI5)
        self._add_instruction("srai_w", Opcode.SRAI_W, 0x00488000, 0xFFFF8000, EncodingFormat.RR_UI5)
        self._add_instruction("rotri_w", Opcode.ROTRI_W, 0x004C8000, 0xFFFF8000, EncodingFormat.RR_UI5)

        # RR_UI6 format instructions
        self._add_instruction("slli_d", Opcode.SLLI_D, 0x00410000, 0xFFFF0000, EncodingFormat.RR_UI6)
        self._add_instruction("srli_d", Opcode.SRLI_D, 0x00450000, 0xFFFF0000, EncodingFormat.RR_UI6)
        self._add_instruction("srai_d", Opcode.SRAI_D, 0x00490000, 0xFFFF0000, EncodingFormat.RR_UI6)
        self._add_instruction("rotri_d", Opcode.ROTRI_D, 0x004D0000, 0xFFFF0000, EncodingFormat.RR_UI6)

        # RR_UI8 format instructions
        self._add_instruction("lddir", Opcode.LDDIR, 0x06400000, 0xFFFC0000, EncodingFormat.RR_UI8)

        # RRR format instructions
        self._add_instruction("add_w", Opcode.ADD_W, 0x00100000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("add_d", Opcode.ADD_D, 0x00108000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("sub_w", Opcode.SUB_W, 0x00110000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("sub_d", Opcode.SUB_D, 0x00118000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("slt", Opcode.SLT, 0x00120000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("sltu", Opcode.SLTU, 0x00128000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("nor", Opcode.NOR, 0x00140000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("and", Opcode.AND, 0x00148000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("or", Opcode.OR, 0x00150000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("xor", Opcode.XOR, 0x00158000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("orn", Opcode.ORN, 0x00160000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("andn", Opcode.ANDN, 0x00168000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("mul_w", Opcode.MUL_W, 0x001C0000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("mulh_w", Opcode.MULH_W, 0x001C8000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("mulh_wu", Opcode.MULH_WU, 0x001D0000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("mul_d", Opcode.MUL_D, 0x001D8000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("mulh_d", Opcode.MULH_D, 0x001E0000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("mulh_du", Opcode.MULH_DU, 0x001E8000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("mulw_d_w", Opcode.MULW_D_W, 0x001F0000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("mulw_d_wu", Opcode.MULW_D_WU, 0x001F8000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("div_w", Opcode.DIV_W, 0x00200000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("mod_w", Opcode.MOD_W, 0x00208000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("div_wu", Opcode.DIV_WU, 0x00210000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("mod_wu", Opcode.MOD_WU, 0x00218000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("div_d", Opcode.DIV_D, 0x00220000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("mod_d", Opcode.MOD_D, 0x00228000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("div_du", Opcode.DIV_DU, 0x00230000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("mod_du", Opcode.MOD_DU, 0x00238000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("sll_w", Opcode.SLL_W, 0x00170000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("srl_w", Opcode.SRL_W, 0x00178000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("sra_w", Opcode.SRA_W, 0x00180000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("sll_d", Opcode.SLL_D, 0x00188000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("srl_d", Opcode.SRL_D, 0x00190000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("sra_d", Opcode.SRA_D, 0x00198000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("rotr_w", Opcode.ROTR_W, 0x001B0000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("rotr_d", Opcode.ROTR_D, 0x001B8000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("maskeqz", Opcode.MASKEQZ, 0x00130000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("masknez", Opcode.MASKNEZ, 0x00138000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("ldx_b", Opcode.LDX_B, 0x38000000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("ldx_h", Opcode.LDX_H, 0x38040000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("ldx_w", Opcode.LDX_W, 0x38080000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("ldx_d", Opcode.LDX_D, 0x380C0000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("stx_b", Opcode.STX_B, 0x38100000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("stx_h", Opcode.STX_H, 0x38140000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("stx_w", Opcode.STX_W, 0x38180000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("stx_d", Opcode.STX_D, 0x381C0000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("ldx_bu", Opcode.LDX_BU, 0x38200000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("ldx_hu", Opcode.LDX_HU, 0x38240000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("ldx_wu", Opcode.LDX_WU, 0x38280000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("ldgt_b", Opcode.LDGT_B, 0x38780000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("ldgt_h", Opcode.LDGT_H, 0x38788000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("ldgt_w", Opcode.LDGT_W, 0x38790000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("ldgt_d", Opcode.LDGT_D, 0x38798000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("ldle_b", Opcode.LDLE_B, 0x387A0000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("ldle_h", Opcode.LDLE_H, 0x387A8000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("ldle_w", Opcode.LDLE_W, 0x387B0000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("ldle_d", Opcode.LDLE_D, 0x387B8000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("stgt_b", Opcode.STGT_B, 0x387C0000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("stgt_h", Opcode.STGT_H, 0x387C8000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("stgt_w", Opcode.STGT_W, 0x387D0000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("stgt_d", Opcode.STGT_D, 0x387D8000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("stle_b", Opcode.STLE_B, 0x387E0000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("stle_h", Opcode.STLE_H, 0x387E8000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("stle_w", Opcode.STLE_W, 0x387F0000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("stle_d", Opcode.STLE_D, 0x387F8000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("amswap_w", Opcode.AMSWAP_W, 0x38600000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("amswap_d", Opcode.AMSWAP_D, 0x38608000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("amadd_w", Opcode.AMADD_W, 0x38610000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("amadd_d", Opcode.AMADD_D, 0x38618000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("amand_w", Opcode.AMAND_W, 0x38620000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("amand_d", Opcode.AMAND_D, 0x38628000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("amor_w", Opcode.AMOR_W, 0x38630000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("amor_d", Opcode.AMOR_D, 0x38638000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("amxor_w", Opcode.AMXOR_W, 0x38640000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("amxor_d", Opcode.AMXOR_D, 0x38648000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("ammax_w", Opcode.AMMAX_W, 0x38650000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("ammax_d", Opcode.AMMAX_D, 0x38658000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("ammin_w", Opcode.AMMIN_W, 0x38660000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("ammin_d", Opcode.AMMIN_D, 0x38668000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("ammax_wu", Opcode.AMMAX_WU, 0x38670000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("ammax_du", Opcode.AMMAX_DU, 0x38678000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("ammin_wu", Opcode.AMMIN_WU, 0x38680000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("ammin_du", Opcode.AMMIN_DU, 0x38688000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("amswap_db_w", Opcode.AMSWAP_DB_W, 0x38690000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("amswap_db_d", Opcode.AMSWAP_DB_D, 0x38698000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("amadd_db_w", Opcode.AMADD_DB_W, 0x386A0000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("amadd_db_d", Opcode.AMADD_DB_D, 0x386A8000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("amand_db_w", Opcode.AMAND_DB_W, 0x386B0000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("amand_db_d", Opcode.AMAND_DB_D, 0x386B8000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("amor_db_w", Opcode.AMOR_DB_W, 0x386C0000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("amor_db_d", Opcode.AMOR_DB_D, 0x386C8000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("amxor_db_w", Opcode.AMXOR_DB_W, 0x386D0000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("amxor_db_d", Opcode.AMXOR_DB_D, 0x386D8000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("ammax_db_w", Opcode.AMMAX_DB_W, 0x386E0000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("ammax_db_d", Opcode.AMMAX_DB_D, 0x386E8000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("ammin_db_w", Opcode.AMMIN_DB_W, 0x386F0000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("ammin_db_d", Opcode.AMMIN_DB_D, 0x386F8000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("ammax_db_wu", Opcode.AMMAX_DB_WU, 0x38700000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("ammax_db_du", Opcode.AMMAX_DB_DU, 0x38708000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("ammin_db_wu", Opcode.AMMIN_DB_WU, 0x38710000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("ammin_db_du", Opcode.AMMIN_DB_DU, 0x38718000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("crc_w_b_w", Opcode.CRC_W_B_W, 0x00240000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("crc_w_h_w", Opcode.CRC_W_H_W, 0x00248000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("crc_w_w_w", Opcode.CRC_W_W_W, 0x00250000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("crc_w_d_w", Opcode.CRC_W_D_W, 0x00258000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("crcc_w_b_w", Opcode.CRCC_W_B_W, 0x00260000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("crcc_w_h_w", Opcode.CRCC_W_H_W, 0x00268000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("crcc_w_w_w", Opcode.CRCC_W_W_W, 0x00270000, 0xFFFF8000, EncodingFormat.RRR)
        self._add_instruction("crcc_w_d_w", Opcode.CRCC_W_D_W, 0x00278000, 0xFFFF8000, EncodingFormat.RRR)

        # RRR_SA2 format instructions
        self._add_instruction("bytepick_w", Opcode.BYTEPICK_W, 0x00080000, 0xFFFE0000, EncodingFormat.RRR_SA2)

        # RRR_SA2P1 format instructions
        self._add_instruction("alsl_w", Opcode.ALSL_W, 0x00040000, 0xFFFE0000, EncodingFormat.RRR_SA2P1)
        self._add_instruction("alsl_wu", Opcode.ALSL_WU, 0x00060000, 0xFFFE0000, EncodingFormat.RRR_SA2P1)
        self._add_instruction("alsl_d", Opcode.ALSL_D, 0x002C0000, 0xFFFE0000, EncodingFormat.RRR_SA2P1)

        # RRR_SA3 format instructions
        self._add_instruction("bytepick_d", Opcode.BYTEPICK_D, 0x000C0000, 0xFFFC0000, EncodingFormat.RRR_SA3)

        # RV_UI1 format instructions
        self._add_instruction("vpickve2gr_d", Opcode.VPICKVE2GR_D, 0x72EFF000, 0xFFFFF800, EncodingFormat.RV_UI1)
        self._add_instruction("vpickve2gr_du", Opcode.VPICKVE2GR_DU, 0x72F3F000, 0xFFFFF800, EncodingFormat.RV_UI1)

        # RV_UI2 format instructions
        self._add_instruction("vpickve2gr_w", Opcode.VPICKVE2GR_W, 0x72EFE000, 0xFFFFF000, EncodingFormat.RV_UI2)
        self._add_instruction("vpickve2gr_wu", Opcode.VPICKVE2GR_WU, 0x72F3E000, 0xFFFFF000, EncodingFormat.RV_UI2)
        self._add_instruction("xvpickve2gr_d", Opcode.XVPICKVE2GR_D, 0x76EFE000, 0xFFFFF000, EncodingFormat.RV_UI2)
        self._add_instruction("xvpickve2gr_du", Opcode.XVPICKVE2GR_DU, 0x76F3E000, 0xFFFFF000, EncodingFormat.RV_UI2)

        # RV_UI3 format instructions
        self._add_instruction("vpickve2gr_h", Opcode.VPICKVE2GR_H, 0x72EFC000, 0xFFFFE000, EncodingFormat.RV_UI3)
        self._add_instruction("vpickve2gr_hu", Opcode.VPICKVE2GR_HU, 0x72F3C000, 0xFFFFE000, EncodingFormat.RV_UI3)
        self._add_instruction("xvpickve2gr_w", Opcode.XVPICKVE2GR_W, 0x76EFC000, 0xFFFFE000, EncodingFormat.RV_UI3)
        self._add_instruction("xvpickve2gr_wu", Opcode.XVPICKVE2GR_WU, 0x76F3C000, 0xFFFFE000, EncodingFormat.RV_UI3)

        # RV_UI4 format instructions
        self._add_instruction("vpickve2gr_b", Opcode.VPICKVE2GR_B, 0x72EF8000, 0xFFFFC000, EncodingFormat.RV_UI4)
        self._add_instruction("vpickve2gr_bu", Opcode.VPICKVE2GR_BU, 0x72F38000, 0xFFFFC000, EncodingFormat.RV_UI4)

        # V_I13 format instructions
        self._add_instruction("vldi", Opcode.VLDI, 0x73E00000, 0xFFFC0000, EncodingFormat.V_I13)
        self._add_instruction("xvldi", Opcode.XVLDI, 0x77E00000, 0xFFFC0000, EncodingFormat.V_I13)

        # VR format instructions
        self._add_instruction("vreplgr2vr_b", Opcode.VREPLGR2VR_B, 0x729F0000, 0xFFFFFC00, EncodingFormat.VR)
        self._add_instruction("vreplgr2vr_h", Opcode.VREPLGR2VR_H, 0x729F0400, 0xFFFFFC00, EncodingFormat.VR)
        self._add_instruction("vreplgr2vr_w", Opcode.VREPLGR2VR_W, 0x729F0800, 0xFFFFFC00, EncodingFormat.VR)
        self._add_instruction("vreplgr2vr_d", Opcode.VREPLGR2VR_D, 0x729F0C00, 0xFFFFFC00, EncodingFormat.VR)
        self._add_instruction("xvreplgr2vr_b", Opcode.XVREPLGR2VR_B, 0x769F0000, 0xFFFFFC00, EncodingFormat.VR)
        self._add_instruction("xvreplgr2vr_h", Opcode.XVREPLGR2VR_H, 0x769F0400, 0xFFFFFC00, EncodingFormat.VR)
        self._add_instruction("xvreplgr2vr_w", Opcode.XVREPLGR2VR_W, 0x769F0800, 0xFFFFFC00, EncodingFormat.VR)
        self._add_instruction("xvreplgr2vr_d", Opcode.XVREPLGR2VR_D, 0x769F0C00, 0xFFFFFC00, EncodingFormat.VR)

        # VR_I10 format instructions
        self._add_instruction("vldrepl_w", Opcode.VLDREPL_W, 0x30200000, 0xFFF00000, EncodingFormat.VR_I10)
        self._add_instruction("xvldrepl_w", Opcode.XVLDREPL_W, 0x32200000, 0xFFF00000, EncodingFormat.VR_I10)

        # VR_I11 format instructions
        self._add_instruction("vldrepl_h", Opcode.VLDREPL_H, 0x30400000, 0xFFE00000, EncodingFormat.VR_I11)
        self._add_instruction("xvldrepl_h", Opcode.XVLDREPL_H, 0x32400000, 0xFFE00000, EncodingFormat.VR_I11)

        # VR_I12 format instructions
        self._add_instruction("vld", Opcode.VLD, 0x2C000000, 0xFFC00000, EncodingFormat.VR_I12)
        self._add_instruction("vst", Opcode.VST, 0x2C400000, 0xFFC00000, EncodingFormat.VR_I12)
        self._add_instruction("vldrepl_b", Opcode.VLDREPL_B, 0x30800000, 0xFFC00000, EncodingFormat.VR_I12)
        self._add_instruction("xvld", Opcode.XVLD, 0x2C800000, 0xFFC00000, EncodingFormat.VR_I12)
        self._add_instruction("xvst", Opcode.XVST, 0x2CC00000, 0xFFC00000, EncodingFormat.VR_I12)
        self._add_instruction("xvldrepl_b", Opcode.XVLDREPL_B, 0x32800000, 0xFFC00000, EncodingFormat.VR_I12)

        # VR_I8I1 format instructions
        self._add_instruction("vstelm_d", Opcode.VSTELM_D, 0x31100000, 0xFFF80000, EncodingFormat.VR_I8I1)

        # VR_I8I2 format instructions
        self._add_instruction("vstelm_w", Opcode.VSTELM_W, 0x31200000, 0xFFF00000, EncodingFormat.VR_I8I2)

        # VR_I8I2X format instructions
        self._add_instruction("xvstelm_d", Opcode.XVSTELM_D, 0x33100000, 0xFFF00000, EncodingFormat.VR_I8I2X)

        # VR_I8I3 format instructions
        self._add_instruction("vstelm_h", Opcode.VSTELM_H, 0x31400000, 0xFFE00000, EncodingFormat.VR_I8I3)

        # VR_I8I3X format instructions
        self._add_instruction("xvstelm_w", Opcode.XVSTELM_W, 0x33200000, 0xFFE00000, EncodingFormat.VR_I8I3X)

        # VR_I8I4 format instructions
        self._add_instruction("vstelm_b", Opcode.VSTELM_B, 0x31800000, 0xFFC00000, EncodingFormat.VR_I8I4)

        # VR_I8I4X format instructions
        self._add_instruction("xvstelm_h", Opcode.XVSTELM_H, 0x33400000, 0xFFC00000, EncodingFormat.VR_I8I4X)

        # VR_I8I5X format instructions
        self._add_instruction("xvstelm_b", Opcode.XVSTELM_B, 0x33800000, 0xFF800000, EncodingFormat.VR_I8I5X)

        # VR_I9 format instructions
        self._add_instruction("vldrepl_d", Opcode.VLDREPL_D, 0x30100000, 0xFFF80000, EncodingFormat.VR_I9)
        self._add_instruction("xvldrepl_d", Opcode.XVLDREPL_D, 0x32100000, 0xFFF80000, EncodingFormat.VR_I9)

        # VR_UI1 format instructions
        self._add_instruction("vinsgr2vr_d", Opcode.VINSGR2VR_D, 0x72EBF000, 0xFFFFF800, EncodingFormat.VR_UI1)

        # VR_UI2 format instructions
        self._add_instruction("vinsgr2vr_w", Opcode.VINSGR2VR_W, 0x72EBE000, 0xFFFFF000, EncodingFormat.VR_UI2)
        self._add_instruction("xvinsgr2vr_d", Opcode.XVINSGR2VR_D, 0x76EBE000, 0xFFFFF000, EncodingFormat.VR_UI2)

        # VR_UI3 format instructions
        self._add_instruction("vinsgr2vr_h", Opcode.VINSGR2VR_H, 0x72EBC000, 0xFFFFE000, EncodingFormat.VR_UI3)
        self._add_instruction("xvinsgr2vr_w", Opcode.XVINSGR2VR_W, 0x76EBC000, 0xFFFFE000, EncodingFormat.VR_UI3)

        # VR_UI4 format instructions
        self._add_instruction("vinsgr2vr_b", Opcode.VINSGR2VR_B, 0x72EB8000, 0xFFFFC000, EncodingFormat.VR_UI4)

        # VRR format instructions
        self._add_instruction("vldx", Opcode.VLDX, 0x38400000, 0xFFFF8000, EncodingFormat.VRR)
        self._add_instruction("vstx", Opcode.VSTX, 0x38440000, 0xFFFF8000, EncodingFormat.VRR)
        self._add_instruction("xvldx", Opcode.XVLDX, 0x38480000, 0xFFFF8000, EncodingFormat.VRR)
        self._add_instruction("xvstx", Opcode.XVSTX, 0x384C0000, 0xFFFF8000, EncodingFormat.VRR)

        # VV format instructions
        self._add_instruction("vneg_b", Opcode.VNEG_B, 0x729C3000, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vneg_h", Opcode.VNEG_H, 0x729C3400, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vneg_w", Opcode.VNEG_W, 0x729C3800, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vneg_d", Opcode.VNEG_D, 0x729C3C00, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vexth_h_b", Opcode.VEXTH_H_B, 0x729EE000, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vexth_w_h", Opcode.VEXTH_W_H, 0x729EE400, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vexth_d_w", Opcode.VEXTH_D_W, 0x729EE800, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vexth_q_d", Opcode.VEXTH_Q_D, 0x729EEC00, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vexth_hu_bu", Opcode.VEXTH_HU_BU, 0x729EF000, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vexth_wu_hu", Opcode.VEXTH_WU_HU, 0x729EF400, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vexth_du_wu", Opcode.VEXTH_DU_WU, 0x729EF800, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vexth_qu_du", Opcode.VEXTH_QU_DU, 0x729EFC00, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vmskltz_b", Opcode.VMSKLTZ_B, 0x729C4000, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vmskltz_h", Opcode.VMSKLTZ_H, 0x729C4400, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vmskltz_w", Opcode.VMSKLTZ_W, 0x729C4800, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vmskltz_d", Opcode.VMSKLTZ_D, 0x729C4C00, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vmskgez_b", Opcode.VMSKGEZ_B, 0x729C5000, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vmsknz_b", Opcode.VMSKNZ_B, 0x729C6000, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vextl_q_d", Opcode.VEXTL_Q_D, 0x73090000, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vextl_qu_du", Opcode.VEXTL_QU_DU, 0x730D0000, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vclo_b", Opcode.VCLO_B, 0x729C0000, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vclo_h", Opcode.VCLO_H, 0x729C0400, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vclo_w", Opcode.VCLO_W, 0x729C0800, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vclo_d", Opcode.VCLO_D, 0x729C0C00, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vclz_b", Opcode.VCLZ_B, 0x729C1000, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vclz_h", Opcode.VCLZ_H, 0x729C1400, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vclz_w", Opcode.VCLZ_W, 0x729C1800, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vclz_d", Opcode.VCLZ_D, 0x729C1C00, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vpcnt_b", Opcode.VPCNT_B, 0x729C2000, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vpcnt_h", Opcode.VPCNT_H, 0x729C2400, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vpcnt_w", Opcode.VPCNT_W, 0x729C2800, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vpcnt_d", Opcode.VPCNT_D, 0x729C2C00, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vflogb_s", Opcode.VFLOGB_S, 0x729CC400, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vflogb_d", Opcode.VFLOGB_D, 0x729CC800, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vfclass_s", Opcode.VFCLASS_S, 0x729CD400, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vfclass_d", Opcode.VFCLASS_D, 0x729CD800, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vfsqrt_s", Opcode.VFSQRT_S, 0x729CE400, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vfsqrt_d", Opcode.VFSQRT_D, 0x729CE800, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vfrecip_s", Opcode.VFRECIP_S, 0x729CF400, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vfrecip_d", Opcode.VFRECIP_D, 0x729CF800, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vfrsqrt_s", Opcode.VFRSQRT_S, 0x729D0400, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vfrsqrt_d", Opcode.VFRSQRT_D, 0x729D0800, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vfcvtl_s_h", Opcode.VFCVTL_S_H, 0x729DE800, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vfcvth_s_h", Opcode.VFCVTH_S_H, 0x729DEC00, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vfcvtl_d_s", Opcode.VFCVTL_D_S, 0x729DF000, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vfcvth_d_s", Opcode.VFCVTH_D_S, 0x729DF400, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vfrint_s", Opcode.VFRINT_S, 0x729D3400, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vfrint_d", Opcode.VFRINT_D, 0x729D3800, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vfrintrm_s", Opcode.VFRINTRM_S, 0x729D4400, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vfrintrm_d", Opcode.VFRINTRM_D, 0x729D4800, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vfrintrp_s", Opcode.VFRINTRP_S, 0x729D5400, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vfrintrp_d", Opcode.VFRINTRP_D, 0x729D5800, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vfrintrz_s", Opcode.VFRINTRZ_S, 0x729D6400, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vfrintrz_d", Opcode.VFRINTRZ_D, 0x729D6800, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vfrintrne_s", Opcode.VFRINTRNE_S, 0x729D7400, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vfrintrne_d", Opcode.VFRINTRNE_D, 0x729D7800, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vftint_w_s", Opcode.VFTINT_W_S, 0x729E3000, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vftint_l_d", Opcode.VFTINT_L_D, 0x729E3400, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vftintrm_w_s", Opcode.VFTINTRM_W_S, 0x729E3800, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vftintrm_l_d", Opcode.VFTINTRM_L_D, 0x729E3C00, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vftintrp_w_s", Opcode.VFTINTRP_W_S, 0x729E4000, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vftintrp_l_d", Opcode.VFTINTRP_L_D, 0x729E4400, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vftintrz_w_s", Opcode.VFTINTRZ_W_S, 0x729E4800, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vftintrz_l_d", Opcode.VFTINTRZ_L_D, 0x729E4C00, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vftintrne_w_s", Opcode.VFTINTRNE_W_S, 0x729E5000, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vftintrne_l_d", Opcode.VFTINTRNE_L_D, 0x729E5400, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vftint_wu_s", Opcode.VFTINT_WU_S, 0x729E5800, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vftint_lu_d", Opcode.VFTINT_LU_D, 0x729E5C00, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vftintrz_wu_s", Opcode.VFTINTRZ_WU_S, 0x729E7000, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vftintrz_lu_d", Opcode.VFTINTRZ_LU_D, 0x729E7400, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vftintl_l_s", Opcode.VFTINTL_L_S, 0x729E8000, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vftinth_l_s", Opcode.VFTINTH_L_S, 0x729E8400, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vftintrml_l_s", Opcode.VFTINTRML_L_S, 0x729E8800, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vftintrmh_l_s", Opcode.VFTINTRMH_L_S, 0x729E8C00, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vftintrpl_l_s", Opcode.VFTINTRPL_L_S, 0x729E9000, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vftintrph_l_s", Opcode.VFTINTRPH_L_S, 0x729E9400, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vftintrzl_l_s", Opcode.VFTINTRZL_L_S, 0x729E9800, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vftintrzh_l_s", Opcode.VFTINTRZH_L_S, 0x729E9C00, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vftintrnel_l_s", Opcode.VFTINTRNEL_L_S, 0x729EA000, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vftintrneh_l_s", Opcode.VFTINTRNEH_L_S, 0x729EA400, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vffint_s_w", Opcode.VFFINT_S_W, 0x729E0000, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vffint_s_wu", Opcode.VFFINT_S_WU, 0x729E0400, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vffint_d_l", Opcode.VFFINT_D_L, 0x729E0800, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vffint_d_lu", Opcode.VFFINT_D_LU, 0x729E0C00, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vffintl_d_w", Opcode.VFFINTL_D_W, 0x729E1000, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vffinth_d_w", Opcode.VFFINTH_D_W, 0x729E1400, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvneg_b", Opcode.XVNEG_B, 0x769C3000, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvneg_h", Opcode.XVNEG_H, 0x769C3400, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvneg_w", Opcode.XVNEG_W, 0x769C3800, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvneg_d", Opcode.XVNEG_D, 0x769C3C00, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvexth_h_b", Opcode.XVEXTH_H_B, 0x769EE000, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvexth_w_h", Opcode.XVEXTH_W_H, 0x769EE400, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvexth_d_w", Opcode.XVEXTH_D_W, 0x769EE800, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvexth_q_d", Opcode.XVEXTH_Q_D, 0x769EEC00, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvexth_hu_bu", Opcode.XVEXTH_HU_BU, 0x769EF000, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvexth_wu_hu", Opcode.XVEXTH_WU_HU, 0x769EF400, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvexth_du_wu", Opcode.XVEXTH_DU_WU, 0x769EF800, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvexth_qu_du", Opcode.XVEXTH_QU_DU, 0x769EFC00, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vext2xv_h_b", Opcode.VEXT2XV_H_B, 0x769F1000, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vext2xv_w_b", Opcode.VEXT2XV_W_B, 0x769F1400, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vext2xv_d_b", Opcode.VEXT2XV_D_B, 0x769F1800, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vext2xv_w_h", Opcode.VEXT2XV_W_H, 0x769F1C00, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vext2xv_d_h", Opcode.VEXT2XV_D_H, 0x769F2000, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vext2xv_d_w", Opcode.VEXT2XV_D_W, 0x769F2400, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vext2xv_hu_bu", Opcode.VEXT2XV_HU_BU, 0x769F2800, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vext2xv_wu_bu", Opcode.VEXT2XV_WU_BU, 0x769F2C00, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vext2xv_du_bu", Opcode.VEXT2XV_DU_BU, 0x769F3000, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vext2xv_wu_hu", Opcode.VEXT2XV_WU_HU, 0x769F3400, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vext2xv_du_hu", Opcode.VEXT2XV_DU_HU, 0x769F3800, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("vext2xv_du_wu", Opcode.VEXT2XV_DU_WU, 0x769F3C00, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvmskltz_b", Opcode.XVMSKLTZ_B, 0x769C4000, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvmskltz_h", Opcode.XVMSKLTZ_H, 0x769C4400, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvmskltz_w", Opcode.XVMSKLTZ_W, 0x769C4800, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvmskltz_d", Opcode.XVMSKLTZ_D, 0x769C4C00, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvmskgez_b", Opcode.XVMSKGEZ_B, 0x769C5000, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvmsknz_b", Opcode.XVMSKNZ_B, 0x769C6000, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvextl_q_d", Opcode.XVEXTL_Q_D, 0x77090000, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvextl_qu_du", Opcode.XVEXTL_QU_DU, 0x770D0000, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvclo_b", Opcode.XVCLO_B, 0x769C0000, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvclo_h", Opcode.XVCLO_H, 0x769C0400, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvclo_w", Opcode.XVCLO_W, 0x769C0800, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvclo_d", Opcode.XVCLO_D, 0x769C0C00, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvclz_b", Opcode.XVCLZ_B, 0x769C1000, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvclz_h", Opcode.XVCLZ_H, 0x769C1400, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvclz_w", Opcode.XVCLZ_W, 0x769C1800, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvclz_d", Opcode.XVCLZ_D, 0x769C1C00, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvpcnt_b", Opcode.XVPCNT_B, 0x769C2000, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvpcnt_h", Opcode.XVPCNT_H, 0x769C2400, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvpcnt_w", Opcode.XVPCNT_W, 0x769C2800, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvpcnt_d", Opcode.XVPCNT_D, 0x769C2C00, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvflogb_s", Opcode.XVFLOGB_S, 0x769CC400, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvflogb_d", Opcode.XVFLOGB_D, 0x769CC800, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvfclass_s", Opcode.XVFCLASS_S, 0x769CD400, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvfclass_d", Opcode.XVFCLASS_D, 0x769CD800, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvfsqrt_s", Opcode.XVFSQRT_S, 0x769CE400, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvfsqrt_d", Opcode.XVFSQRT_D, 0x769CE800, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvfrecip_s", Opcode.XVFRECIP_S, 0x769CF400, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvfrecip_d", Opcode.XVFRECIP_D, 0x769CF800, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvfrsqrt_s", Opcode.XVFRSQRT_S, 0x769D0400, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvfrsqrt_d", Opcode.XVFRSQRT_D, 0x769D0800, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvfcvtl_s_h", Opcode.XVFCVTL_S_H, 0x769DE800, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvfcvth_s_h", Opcode.XVFCVTH_S_H, 0x769DEC00, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvfcvtl_d_s", Opcode.XVFCVTL_D_S, 0x769DF000, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvfcvth_d_s", Opcode.XVFCVTH_D_S, 0x769DF400, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvfrintrne_s", Opcode.XVFRINTRNE_S, 0x769D7400, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvfrintrne_d", Opcode.XVFRINTRNE_D, 0x769D7800, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvfrintrz_s", Opcode.XVFRINTRZ_S, 0x769D6400, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvfrintrz_d", Opcode.XVFRINTRZ_D, 0x769D6800, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvfrintrp_s", Opcode.XVFRINTRP_S, 0x769D5400, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvfrintrp_d", Opcode.XVFRINTRP_D, 0x769D5800, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvfrintrm_s", Opcode.XVFRINTRM_S, 0x769D4400, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvfrintrm_d", Opcode.XVFRINTRM_D, 0x769D4800, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvfrint_s", Opcode.XVFRINT_S, 0x769D3400, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvfrint_d", Opcode.XVFRINT_D, 0x769D3800, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvftintrne_w_s", Opcode.XVFTINTRNE_W_S, 0x769E5000, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvftintrne_l_d", Opcode.XVFTINTRNE_L_D, 0x769E5400, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvftintrz_w_s", Opcode.XVFTINTRZ_W_S, 0x769E4800, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvftintrz_l_d", Opcode.XVFTINTRZ_L_D, 0x769E4C00, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvftintrp_w_s", Opcode.XVFTINTRP_W_S, 0x769E4000, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvftintrp_l_d", Opcode.XVFTINTRP_L_D, 0x769E4400, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvftintrm_w_s", Opcode.XVFTINTRM_W_S, 0x769E3800, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvftintrm_l_d", Opcode.XVFTINTRM_L_D, 0x769E3C00, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvftint_w_s", Opcode.XVFTINT_W_S, 0x769E3000, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvftint_l_d", Opcode.XVFTINT_L_D, 0x769E3400, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvftintrz_wu_s", Opcode.XVFTINTRZ_WU_S, 0x769E7000, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvftintrz_lu_d", Opcode.XVFTINTRZ_LU_D, 0x769E7400, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvftint_wu_s", Opcode.XVFTINT_WU_S, 0x769E5800, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvftint_lu_d", Opcode.XVFTINT_LU_D, 0x769E5C00, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvftintrnel_l_s", Opcode.XVFTINTRNEL_L_S, 0x769EA000, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvftintrneh_l_s", Opcode.XVFTINTRNEH_L_S, 0x769EA400, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvftintrzl_l_s", Opcode.XVFTINTRZL_L_S, 0x769E9800, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvftintrzh_l_s", Opcode.XVFTINTRZH_L_S, 0x769E9C00, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvftintrpl_l_s", Opcode.XVFTINTRPL_L_S, 0x769E9000, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvftintrph_l_s", Opcode.XVFTINTRPH_L_S, 0x769E9400, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvftintrml_l_s", Opcode.XVFTINTRML_L_S, 0x769E8800, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvftintrmh_l_s", Opcode.XVFTINTRMH_L_S, 0x769E8C00, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvftintl_l_s", Opcode.XVFTINTL_L_S, 0x769E8000, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvftinth_l_s", Opcode.XVFTINTH_L_S, 0x769E8400, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvffint_s_w", Opcode.XVFFINT_S_W, 0x769E0000, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvffint_d_l", Opcode.XVFFINT_D_L, 0x769E0800, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvffint_s_wu", Opcode.XVFFINT_S_WU, 0x769E0400, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvffint_d_lu", Opcode.XVFFINT_D_LU, 0x769E0C00, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvffintl_d_w", Opcode.XVFFINTL_D_W, 0x769E1000, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvffinth_d_w", Opcode.XVFFINTH_D_W, 0x769E1400, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvreplve0_b", Opcode.XVREPLVE0_B, 0x77070000, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvreplve0_h", Opcode.XVREPLVE0_H, 0x77078000, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvreplve0_w", Opcode.XVREPLVE0_W, 0x7707C000, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvreplve0_d", Opcode.XVREPLVE0_D, 0x7707E000, 0xFFFFFC00, EncodingFormat.VV)
        self._add_instruction("xvreplve0_q", Opcode.XVREPLVE0_Q, 0x7707F000, 0xFFFFFC00, EncodingFormat.VV)

        # VV_I5 format instructions
        self._add_instruction("vmaxi_b", Opcode.VMAXI_B, 0x72900000, 0xFFFF8000, EncodingFormat.VV_I5)
        self._add_instruction("vmaxi_h", Opcode.VMAXI_H, 0x72908000, 0xFFFF8000, EncodingFormat.VV_I5)
        self._add_instruction("vmaxi_w", Opcode.VMAXI_W, 0x72910000, 0xFFFF8000, EncodingFormat.VV_I5)
        self._add_instruction("vmaxi_d", Opcode.VMAXI_D, 0x72918000, 0xFFFF8000, EncodingFormat.VV_I5)
        self._add_instruction("vmini_b", Opcode.VMINI_B, 0x72920000, 0xFFFF8000, EncodingFormat.VV_I5)
        self._add_instruction("vmini_h", Opcode.VMINI_H, 0x72928000, 0xFFFF8000, EncodingFormat.VV_I5)
        self._add_instruction("vmini_w", Opcode.VMINI_W, 0x72930000, 0xFFFF8000, EncodingFormat.VV_I5)
        self._add_instruction("vmini_d", Opcode.VMINI_D, 0x72938000, 0xFFFF8000, EncodingFormat.VV_I5)
        self._add_instruction("vseqi_b", Opcode.VSEQI_B, 0x72800000, 0xFFFF8000, EncodingFormat.VV_I5)
        self._add_instruction("vseqi_h", Opcode.VSEQI_H, 0x72808000, 0xFFFF8000, EncodingFormat.VV_I5)
        self._add_instruction("vseqi_w", Opcode.VSEQI_W, 0x72810000, 0xFFFF8000, EncodingFormat.VV_I5)
        self._add_instruction("vseqi_d", Opcode.VSEQI_D, 0x72818000, 0xFFFF8000, EncodingFormat.VV_I5)
        self._add_instruction("vslei_b", Opcode.VSLEI_B, 0x72820000, 0xFFFF8000, EncodingFormat.VV_I5)
        self._add_instruction("vslei_h", Opcode.VSLEI_H, 0x72828000, 0xFFFF8000, EncodingFormat.VV_I5)
        self._add_instruction("vslei_w", Opcode.VSLEI_W, 0x72830000, 0xFFFF8000, EncodingFormat.VV_I5)
        self._add_instruction("vslei_d", Opcode.VSLEI_D, 0x72838000, 0xFFFF8000, EncodingFormat.VV_I5)
        self._add_instruction("vslti_b", Opcode.VSLTI_B, 0x72860000, 0xFFFF8000, EncodingFormat.VV_I5)
        self._add_instruction("vslti_h", Opcode.VSLTI_H, 0x72868000, 0xFFFF8000, EncodingFormat.VV_I5)
        self._add_instruction("vslti_w", Opcode.VSLTI_W, 0x72870000, 0xFFFF8000, EncodingFormat.VV_I5)
        self._add_instruction("vslti_d", Opcode.VSLTI_D, 0x72878000, 0xFFFF8000, EncodingFormat.VV_I5)
        self._add_instruction("xvmaxi_b", Opcode.XVMAXI_B, 0x76900000, 0xFFFF8000, EncodingFormat.VV_I5)
        self._add_instruction("xvmaxi_h", Opcode.XVMAXI_H, 0x76908000, 0xFFFF8000, EncodingFormat.VV_I5)
        self._add_instruction("xvmaxi_w", Opcode.XVMAXI_W, 0x76910000, 0xFFFF8000, EncodingFormat.VV_I5)
        self._add_instruction("xvmaxi_d", Opcode.XVMAXI_D, 0x76918000, 0xFFFF8000, EncodingFormat.VV_I5)
        self._add_instruction("xvmini_b", Opcode.XVMINI_B, 0x76920000, 0xFFFF8000, EncodingFormat.VV_I5)
        self._add_instruction("xvmini_h", Opcode.XVMINI_H, 0x76928000, 0xFFFF8000, EncodingFormat.VV_I5)
        self._add_instruction("xvmini_w", Opcode.XVMINI_W, 0x76930000, 0xFFFF8000, EncodingFormat.VV_I5)
        self._add_instruction("xvmini_d", Opcode.XVMINI_D, 0x76938000, 0xFFFF8000, EncodingFormat.VV_I5)
        self._add_instruction("xvseqi_b", Opcode.XVSEQI_B, 0x76800000, 0xFFFF8000, EncodingFormat.VV_I5)
        self._add_instruction("xvseqi_h", Opcode.XVSEQI_H, 0x76808000, 0xFFFF8000, EncodingFormat.VV_I5)
        self._add_instruction("xvseqi_w", Opcode.XVSEQI_W, 0x76810000, 0xFFFF8000, EncodingFormat.VV_I5)
        self._add_instruction("xvseqi_d", Opcode.XVSEQI_D, 0x76818000, 0xFFFF8000, EncodingFormat.VV_I5)
        self._add_instruction("xvslei_b", Opcode.XVSLEI_B, 0x76820000, 0xFFFF8000, EncodingFormat.VV_I5)
        self._add_instruction("xvslei_h", Opcode.XVSLEI_H, 0x76828000, 0xFFFF8000, EncodingFormat.VV_I5)
        self._add_instruction("xvslei_w", Opcode.XVSLEI_W, 0x76830000, 0xFFFF8000, EncodingFormat.VV_I5)
        self._add_instruction("xvslei_d", Opcode.XVSLEI_D, 0x76838000, 0xFFFF8000, EncodingFormat.VV_I5)
        self._add_instruction("xvslti_b", Opcode.XVSLTI_B, 0x76860000, 0xFFFF8000, EncodingFormat.VV_I5)
        self._add_instruction("xvslti_h", Opcode.XVSLTI_H, 0x76868000, 0xFFFF8000, EncodingFormat.VV_I5)
        self._add_instruction("xvslti_w", Opcode.XVSLTI_W, 0x76870000, 0xFFFF8000, EncodingFormat.VV_I5)
        self._add_instruction("xvslti_d", Opcode.XVSLTI_D, 0x76878000, 0xFFFF8000, EncodingFormat.VV_I5)

        # VV_UI1 format instructions
        self._add_instruction("vreplvei_d", Opcode.VREPLVEI_D, 0x72F7F000, 0xFFFFF800, EncodingFormat.VV_UI1)
        self._add_instruction("xvrepl128vei_d", Opcode.XVREPL128VEI_D, 0x76F7F000, 0xFFFFF800, EncodingFormat.VV_UI1)

        # VV_UI2 format instructions
        self._add_instruction("vreplvei_w", Opcode.VREPLVEI_W, 0x72F7E000, 0xFFFFF000, EncodingFormat.VV_UI2)
        self._add_instruction("xvrepl128vei_w", Opcode.XVREPL128VEI_W, 0x76F7E000, 0xFFFFF000, EncodingFormat.VV_UI2)
        self._add_instruction("xvinsve0_d", Opcode.XVINSVE0_D, 0x76FFE000, 0xFFFFF000, EncodingFormat.VV_UI2)
        self._add_instruction("xvpickve_d", Opcode.XVPICKVE_D, 0x7703E000, 0xFFFFF000, EncodingFormat.VV_UI2)

        # VV_UI3 format instructions
        self._add_instruction("vsat_b", Opcode.VSAT_B, 0x73242000, 0xFFFFE000, EncodingFormat.VV_UI3)
        self._add_instruction("vsat_bu", Opcode.VSAT_BU, 0x73282000, 0xFFFFE000, EncodingFormat.VV_UI3)
        self._add_instruction("vslli_b", Opcode.VSLLI_B, 0x732C2000, 0xFFFFE000, EncodingFormat.VV_UI3)
        self._add_instruction("vsrli_b", Opcode.VSRLI_B, 0x73302000, 0xFFFFE000, EncodingFormat.VV_UI3)
        self._add_instruction("vsrai_b", Opcode.VSRAI_B, 0x73342000, 0xFFFFE000, EncodingFormat.VV_UI3)
        self._add_instruction("vrotri_b", Opcode.VROTRI_B, 0x72A02000, 0xFFFFE000, EncodingFormat.VV_UI3)
        self._add_instruction("vsllwil_h_b", Opcode.VSLLWIL_H_B, 0x73082000, 0xFFFFE000, EncodingFormat.VV_UI3)
        self._add_instruction("vsllwil_hu_bu", Opcode.VSLLWIL_HU_BU, 0x730C2000, 0xFFFFE000, EncodingFormat.VV_UI3)
        self._add_instruction("vsrlri_b", Opcode.VSRLRI_B, 0x72A42000, 0xFFFFE000, EncodingFormat.VV_UI3)
        self._add_instruction("vsrari_b", Opcode.VSRARI_B, 0x72A82000, 0xFFFFE000, EncodingFormat.VV_UI3)
        self._add_instruction("vbitclri_b", Opcode.VBITCLRI_B, 0x73102000, 0xFFFFE000, EncodingFormat.VV_UI3)
        self._add_instruction("vbitseti_b", Opcode.VBITSETI_B, 0x73142000, 0xFFFFE000, EncodingFormat.VV_UI3)
        self._add_instruction("vbitrevi_b", Opcode.VBITREVI_B, 0x73182000, 0xFFFFE000, EncodingFormat.VV_UI3)
        self._add_instruction("vreplvei_h", Opcode.VREPLVEI_H, 0x72F7C000, 0xFFFFE000, EncodingFormat.VV_UI3)
        self._add_instruction("xvsat_b", Opcode.XVSAT_B, 0x77242000, 0xFFFFE000, EncodingFormat.VV_UI3)
        self._add_instruction("xvsat_bu", Opcode.XVSAT_BU, 0x77282000, 0xFFFFE000, EncodingFormat.VV_UI3)
        self._add_instruction("xvslli_b", Opcode.XVSLLI_B, 0x772C2000, 0xFFFFE000, EncodingFormat.VV_UI3)
        self._add_instruction("xvsrli_b", Opcode.XVSRLI_B, 0x77302000, 0xFFFFE000, EncodingFormat.VV_UI3)
        self._add_instruction("xvsrai_b", Opcode.XVSRAI_B, 0x77342000, 0xFFFFE000, EncodingFormat.VV_UI3)
        self._add_instruction("xvrotri_b", Opcode.XVROTRI_B, 0x76A02000, 0xFFFFE000, EncodingFormat.VV_UI3)
        self._add_instruction("xvsllwil_h_b", Opcode.XVSLLWIL_H_B, 0x77082000, 0xFFFFE000, EncodingFormat.VV_UI3)
        self._add_instruction("xvsllwil_hu_bu", Opcode.XVSLLWIL_HU_BU, 0x770C2000, 0xFFFFE000, EncodingFormat.VV_UI3)
        self._add_instruction("xvsrlri_b", Opcode.XVSRLRI_B, 0x76A42000, 0xFFFFE000, EncodingFormat.VV_UI3)
        self._add_instruction("xvsrari_b", Opcode.XVSRARI_B, 0x76A82000, 0xFFFFE000, EncodingFormat.VV_UI3)
        self._add_instruction("xvbitclri_b", Opcode.XVBITCLRI_B, 0x77102000, 0xFFFFE000, EncodingFormat.VV_UI3)
        self._add_instruction("xvbitseti_b", Opcode.XVBITSETI_B, 0x77142000, 0xFFFFE000, EncodingFormat.VV_UI3)
        self._add_instruction("xvbitrevi_b", Opcode.XVBITREVI_B, 0x77182000, 0xFFFFE000, EncodingFormat.VV_UI3)
        self._add_instruction("xvrepl128vei_h", Opcode.XVREPL128VEI_H, 0x76F7C000, 0xFFFFE000, EncodingFormat.VV_UI3)
        self._add_instruction("xvinsve0_w", Opcode.XVINSVE0_W, 0x76FFC000, 0xFFFFE000, EncodingFormat.VV_UI3)
        self._add_instruction("xvpickve_w", Opcode.XVPICKVE_W, 0x7703C000, 0xFFFFE000, EncodingFormat.VV_UI3)

        # VV_UI4 format instructions
        self._add_instruction("vsat_h", Opcode.VSAT_H, 0x73244000, 0xFFFFC000, EncodingFormat.VV_UI4)
        self._add_instruction("vsat_hu", Opcode.VSAT_HU, 0x73284000, 0xFFFFC000, EncodingFormat.VV_UI4)
        self._add_instruction("vslli_h", Opcode.VSLLI_H, 0x732C4000, 0xFFFFC000, EncodingFormat.VV_UI4)
        self._add_instruction("vsrli_h", Opcode.VSRLI_H, 0x73304000, 0xFFFFC000, EncodingFormat.VV_UI4)
        self._add_instruction("vsrai_h", Opcode.VSRAI_H, 0x73344000, 0xFFFFC000, EncodingFormat.VV_UI4)
        self._add_instruction("vrotri_h", Opcode.VROTRI_H, 0x72A04000, 0xFFFFC000, EncodingFormat.VV_UI4)
        self._add_instruction("vsllwil_w_h", Opcode.VSLLWIL_W_H, 0x73084000, 0xFFFFC000, EncodingFormat.VV_UI4)
        self._add_instruction("vsllwil_wu_hu", Opcode.VSLLWIL_WU_HU, 0x730C4000, 0xFFFFC000, EncodingFormat.VV_UI4)
        self._add_instruction("vsrlri_h", Opcode.VSRLRI_H, 0x72A44000, 0xFFFFC000, EncodingFormat.VV_UI4)
        self._add_instruction("vsrari_h", Opcode.VSRARI_H, 0x72A84000, 0xFFFFC000, EncodingFormat.VV_UI4)
        self._add_instruction("vsrlni_b_h", Opcode.VSRLNI_B_H, 0x73404000, 0xFFFFC000, EncodingFormat.VV_UI4)
        self._add_instruction("vsrani_b_h", Opcode.VSRANI_B_H, 0x73584000, 0xFFFFC000, EncodingFormat.VV_UI4)
        self._add_instruction("vsrlrni_b_h", Opcode.VSRLRNI_B_H, 0x73444000, 0xFFFFC000, EncodingFormat.VV_UI4)
        self._add_instruction("vsrarni_b_h", Opcode.VSRARNI_B_H, 0x735C4000, 0xFFFFC000, EncodingFormat.VV_UI4)
        self._add_instruction("vssrlni_b_h", Opcode.VSSRLNI_B_H, 0x73484000, 0xFFFFC000, EncodingFormat.VV_UI4)
        self._add_instruction("vssrani_b_h", Opcode.VSSRANI_B_H, 0x73604000, 0xFFFFC000, EncodingFormat.VV_UI4)
        self._add_instruction("vssrlni_bu_h", Opcode.VSSRLNI_BU_H, 0x734C4000, 0xFFFFC000, EncodingFormat.VV_UI4)
        self._add_instruction("vssrani_bu_h", Opcode.VSSRANI_BU_H, 0x73644000, 0xFFFFC000, EncodingFormat.VV_UI4)
        self._add_instruction("vssrlrni_b_h", Opcode.VSSRLRNI_B_H, 0x73504000, 0xFFFFC000, EncodingFormat.VV_UI4)
        self._add_instruction("vssrarni_b_h", Opcode.VSSRARNI_B_H, 0x73684000, 0xFFFFC000, EncodingFormat.VV_UI4)
        self._add_instruction("vssrlrni_bu_h", Opcode.VSSRLRNI_BU_H, 0x73544000, 0xFFFFC000, EncodingFormat.VV_UI4)
        self._add_instruction("vssrarni_bu_h", Opcode.VSSRARNI_BU_H, 0x736C4000, 0xFFFFC000, EncodingFormat.VV_UI4)
        self._add_instruction("vbitclri_h", Opcode.VBITCLRI_H, 0x73104000, 0xFFFFC000, EncodingFormat.VV_UI4)
        self._add_instruction("vbitseti_h", Opcode.VBITSETI_H, 0x73144000, 0xFFFFC000, EncodingFormat.VV_UI4)
        self._add_instruction("vbitrevi_h", Opcode.VBITREVI_H, 0x73184000, 0xFFFFC000, EncodingFormat.VV_UI4)
        self._add_instruction("vreplvei_b", Opcode.VREPLVEI_B, 0x72F78000, 0xFFFFC000, EncodingFormat.VV_UI4)
        self._add_instruction("xvsat_h", Opcode.XVSAT_H, 0x77244000, 0xFFFFC000, EncodingFormat.VV_UI4)
        self._add_instruction("xvsat_hu", Opcode.XVSAT_HU, 0x77284000, 0xFFFFC000, EncodingFormat.VV_UI4)
        self._add_instruction("xvslli_h", Opcode.XVSLLI_H, 0x772C4000, 0xFFFFC000, EncodingFormat.VV_UI4)
        self._add_instruction("xvsrli_h", Opcode.XVSRLI_H, 0x77304000, 0xFFFFC000, EncodingFormat.VV_UI4)
        self._add_instruction("xvsrai_h", Opcode.XVSRAI_H, 0x77344000, 0xFFFFC000, EncodingFormat.VV_UI4)
        self._add_instruction("xvrotri_h", Opcode.XVROTRI_H, 0x76A04000, 0xFFFFC000, EncodingFormat.VV_UI4)
        self._add_instruction("xvsllwil_w_h", Opcode.XVSLLWIL_W_H, 0x77084000, 0xFFFFC000, EncodingFormat.VV_UI4)
        self._add_instruction("xvsllwil_wu_hu", Opcode.XVSLLWIL_WU_HU, 0x770C4000, 0xFFFFC000, EncodingFormat.VV_UI4)
        self._add_instruction("xvsrlri_h", Opcode.XVSRLRI_H, 0x76A44000, 0xFFFFC000, EncodingFormat.VV_UI4)
        self._add_instruction("xvsrari_h", Opcode.XVSRARI_H, 0x76A84000, 0xFFFFC000, EncodingFormat.VV_UI4)
        self._add_instruction("xvsrlni_b_h", Opcode.XVSRLNI_B_H, 0x77404000, 0xFFFFC000, EncodingFormat.VV_UI4)
        self._add_instruction("xvsrani_b_h", Opcode.XVSRANI_B_H, 0x77584000, 0xFFFFC000, EncodingFormat.VV_UI4)
        self._add_instruction("xvsrlrni_b_h", Opcode.XVSRLRNI_B_H, 0x77444000, 0xFFFFC000, EncodingFormat.VV_UI4)
        self._add_instruction("xvsrarni_b_h", Opcode.XVSRARNI_B_H, 0x775C4000, 0xFFFFC000, EncodingFormat.VV_UI4)
        self._add_instruction("xvssrlni_b_h", Opcode.XVSSRLNI_B_H, 0x77484000, 0xFFFFC000, EncodingFormat.VV_UI4)
        self._add_instruction("xvssrani_b_h", Opcode.XVSSRANI_B_H, 0x77604000, 0xFFFFC000, EncodingFormat.VV_UI4)
        self._add_instruction("xvssrlni_bu_h", Opcode.XVSSRLNI_BU_H, 0x774C4000, 0xFFFFC000, EncodingFormat.VV_UI4)
        self._add_instruction("xvssrani_bu_h", Opcode.XVSSRANI_BU_H, 0x77644000, 0xFFFFC000, EncodingFormat.VV_UI4)
        self._add_instruction("xvssrlrni_b_h", Opcode.XVSSRLRNI_B_H, 0x77504000, 0xFFFFC000, EncodingFormat.VV_UI4)
        self._add_instruction("xvssrarni_b_h", Opcode.XVSSRARNI_B_H, 0x77684000, 0xFFFFC000, EncodingFormat.VV_UI4)
        self._add_instruction("xvssrlrni_bu_h", Opcode.XVSSRLRNI_BU_H, 0x77544000, 0xFFFFC000, EncodingFormat.VV_UI4)
        self._add_instruction("xvssrarni_bu_h", Opcode.XVSSRARNI_BU_H, 0x776C4000, 0xFFFFC000, EncodingFormat.VV_UI4)
        self._add_instruction("xvbitclri_h", Opcode.XVBITCLRI_H, 0x77104000, 0xFFFFC000, EncodingFormat.VV_UI4)
        self._add_instruction("xvbitseti_h", Opcode.XVBITSETI_H, 0x77144000, 0xFFFFC000, EncodingFormat.VV_UI4)
        self._add_instruction("xvbitrevi_h", Opcode.XVBITREVI_H, 0x77184000, 0xFFFFC000, EncodingFormat.VV_UI4)
        self._add_instruction("xvrepl128vei_b", Opcode.XVREPL128VEI_B, 0x76F78000, 0xFFFFC000, EncodingFormat.VV_UI4)

        # VV_UI5 format instructions
        self._add_instruction("vaddi_bu", Opcode.VADDI_BU, 0x728A0000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("vaddi_hu", Opcode.VADDI_HU, 0x728A8000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("vaddi_wu", Opcode.VADDI_WU, 0x728B0000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("vaddi_du", Opcode.VADDI_DU, 0x728B8000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("vsubi_bu", Opcode.VSUBI_BU, 0x728C0000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("vsubi_hu", Opcode.VSUBI_HU, 0x728C8000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("vsubi_wu", Opcode.VSUBI_WU, 0x728D0000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("vsubi_du", Opcode.VSUBI_DU, 0x728D8000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("vmaxi_bu", Opcode.VMAXI_BU, 0x72940000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("vmaxi_hu", Opcode.VMAXI_HU, 0x72948000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("vmaxi_wu", Opcode.VMAXI_WU, 0x72950000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("vmaxi_du", Opcode.VMAXI_DU, 0x72958000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("vmini_bu", Opcode.VMINI_BU, 0x72960000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("vmini_hu", Opcode.VMINI_HU, 0x72968000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("vmini_wu", Opcode.VMINI_WU, 0x72970000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("vmini_du", Opcode.VMINI_DU, 0x72978000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("vsat_w", Opcode.VSAT_W, 0x73248000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("vsat_wu", Opcode.VSAT_WU, 0x73288000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("vslli_w", Opcode.VSLLI_W, 0x732C8000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("vsrli_w", Opcode.VSRLI_W, 0x73308000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("vsrai_w", Opcode.VSRAI_W, 0x73348000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("vrotri_w", Opcode.VROTRI_W, 0x72A08000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("vsllwil_d_w", Opcode.VSLLWIL_D_W, 0x73088000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("vsllwil_du_wu", Opcode.VSLLWIL_DU_WU, 0x730C8000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("vsrlri_w", Opcode.VSRLRI_W, 0x72A48000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("vsrari_w", Opcode.VSRARI_W, 0x72A88000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("vsrlni_h_w", Opcode.VSRLNI_H_W, 0x73408000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("vsrani_h_w", Opcode.VSRANI_H_W, 0x73588000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("vsrlrni_h_w", Opcode.VSRLRNI_H_W, 0x73448000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("vsrarni_h_w", Opcode.VSRARNI_H_W, 0x735C8000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("vssrlni_h_w", Opcode.VSSRLNI_H_W, 0x73488000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("vssrani_h_w", Opcode.VSSRANI_H_W, 0x73608000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("vssrlni_hu_w", Opcode.VSSRLNI_HU_W, 0x734C8000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("vssrani_hu_w", Opcode.VSSRANI_HU_W, 0x73648000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("vssrlrni_h_w", Opcode.VSSRLRNI_H_W, 0x73508000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("vssrarni_h_w", Opcode.VSSRARNI_H_W, 0x73688000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("vssrlrni_hu_w", Opcode.VSSRLRNI_HU_W, 0x73548000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("vssrarni_hu_w", Opcode.VSSRARNI_HU_W, 0x736C8000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("vbitclri_w", Opcode.VBITCLRI_W, 0x73108000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("vbitseti_w", Opcode.VBITSETI_W, 0x73148000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("vbitrevi_w", Opcode.VBITREVI_W, 0x73188000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("vfrstpi_b", Opcode.VFRSTPI_B, 0x729A0000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("vfrstpi_h", Opcode.VFRSTPI_H, 0x729A8000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("vslei_bu", Opcode.VSLEI_BU, 0x72840000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("vslei_hu", Opcode.VSLEI_HU, 0x72848000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("vslei_wu", Opcode.VSLEI_WU, 0x72850000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("vslei_du", Opcode.VSLEI_DU, 0x72858000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("vslti_bu", Opcode.VSLTI_BU, 0x72880000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("vslti_hu", Opcode.VSLTI_HU, 0x72888000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("vslti_wu", Opcode.VSLTI_WU, 0x72890000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("vslti_du", Opcode.VSLTI_DU, 0x72898000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("vbsll_v", Opcode.VBSLL_V, 0x728E0000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("vbsrl_v", Opcode.VBSRL_V, 0x728E8000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("xvaddi_bu", Opcode.XVADDI_BU, 0x768A0000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("xvaddi_hu", Opcode.XVADDI_HU, 0x768A8000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("xvaddi_wu", Opcode.XVADDI_WU, 0x768B0000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("xvaddi_du", Opcode.XVADDI_DU, 0x768B8000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("xvsubi_bu", Opcode.XVSUBI_BU, 0x768C0000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("xvsubi_hu", Opcode.XVSUBI_HU, 0x768C8000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("xvsubi_wu", Opcode.XVSUBI_WU, 0x768D0000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("xvsubi_du", Opcode.XVSUBI_DU, 0x768D8000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("xvmaxi_bu", Opcode.XVMAXI_BU, 0x76940000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("xvmaxi_hu", Opcode.XVMAXI_HU, 0x76948000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("xvmaxi_wu", Opcode.XVMAXI_WU, 0x76950000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("xvmaxi_du", Opcode.XVMAXI_DU, 0x76958000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("xvmini_bu", Opcode.XVMINI_BU, 0x76960000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("xvmini_hu", Opcode.XVMINI_HU, 0x76968000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("xvmini_wu", Opcode.XVMINI_WU, 0x76970000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("xvmini_du", Opcode.XVMINI_DU, 0x76978000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("xvsat_w", Opcode.XVSAT_W, 0x77248000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("xvsat_wu", Opcode.XVSAT_WU, 0x77288000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("xvslli_w", Opcode.XVSLLI_W, 0x772C8000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("xvsrli_w", Opcode.XVSRLI_W, 0x77308000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("xvsrai_w", Opcode.XVSRAI_W, 0x77348000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("xvrotri_w", Opcode.XVROTRI_W, 0x76A08000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("xvsllwil_d_w", Opcode.XVSLLWIL_D_W, 0x77088000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("xvsllwil_du_wu", Opcode.XVSLLWIL_DU_WU, 0x770C8000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("xvsrlri_w", Opcode.XVSRLRI_W, 0x76A48000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("xvsrari_w", Opcode.XVSRARI_W, 0x76A88000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("xvsrlni_h_w", Opcode.XVSRLNI_H_W, 0x77408000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("xvsrani_h_w", Opcode.XVSRANI_H_W, 0x77588000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("xvsrlrni_h_w", Opcode.XVSRLRNI_H_W, 0x77448000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("xvsrarni_h_w", Opcode.XVSRARNI_H_W, 0x775C8000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("xvssrlni_h_w", Opcode.XVSSRLNI_H_W, 0x77488000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("xvssrani_h_w", Opcode.XVSSRANI_H_W, 0x77608000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("xvssrlni_hu_w", Opcode.XVSSRLNI_HU_W, 0x774C8000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("xvssrani_hu_w", Opcode.XVSSRANI_HU_W, 0x77648000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("xvssrlrni_h_w", Opcode.XVSSRLRNI_H_W, 0x77508000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("xvssrarni_h_w", Opcode.XVSSRARNI_H_W, 0x77688000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("xvssrlrni_hu_w", Opcode.XVSSRLRNI_HU_W, 0x77548000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("xvssrarni_hu_w", Opcode.XVSSRARNI_HU_W, 0x776C8000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("xvbitclri_w", Opcode.XVBITCLRI_W, 0x77108000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("xvbitseti_w", Opcode.XVBITSETI_W, 0x77148000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("xvbitrevi_w", Opcode.XVBITREVI_W, 0x77188000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("xvfrstpi_b", Opcode.XVFRSTPI_B, 0x769A0000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("xvfrstpi_h", Opcode.XVFRSTPI_H, 0x769A8000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("xvslei_bu", Opcode.XVSLEI_BU, 0x76840000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("xvslei_hu", Opcode.XVSLEI_HU, 0x76848000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("xvslei_wu", Opcode.XVSLEI_WU, 0x76850000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("xvslei_du", Opcode.XVSLEI_DU, 0x76858000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("xvslti_bu", Opcode.XVSLTI_BU, 0x76880000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("xvslti_hu", Opcode.XVSLTI_HU, 0x76888000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("xvslti_wu", Opcode.XVSLTI_WU, 0x76890000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("xvslti_du", Opcode.XVSLTI_DU, 0x76898000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("xvbsll_v", Opcode.XVBSLL_V, 0x768E0000, 0xFFFF8000, EncodingFormat.VV_UI5)
        self._add_instruction("xvbsrl_v", Opcode.XVBSRL_V, 0x768E8000, 0xFFFF8000, EncodingFormat.VV_UI5)

        # VV_UI6 format instructions
        self._add_instruction("vsat_d", Opcode.VSAT_D, 0x73250000, 0xFFFF0000, EncodingFormat.VV_UI6)
        self._add_instruction("vsat_du", Opcode.VSAT_DU, 0x73290000, 0xFFFF0000, EncodingFormat.VV_UI6)
        self._add_instruction("vslli_d", Opcode.VSLLI_D, 0x732D0000, 0xFFFF0000, EncodingFormat.VV_UI6)
        self._add_instruction("vsrli_d", Opcode.VSRLI_D, 0x73310000, 0xFFFF0000, EncodingFormat.VV_UI6)
        self._add_instruction("vsrai_d", Opcode.VSRAI_D, 0x73350000, 0xFFFF0000, EncodingFormat.VV_UI6)
        self._add_instruction("vrotri_d", Opcode.VROTRI_D, 0x72A10000, 0xFFFF0000, EncodingFormat.VV_UI6)
        self._add_instruction("vsrlri_d", Opcode.VSRLRI_D, 0x72A50000, 0xFFFF0000, EncodingFormat.VV_UI6)
        self._add_instruction("vsrari_d", Opcode.VSRARI_D, 0x72A90000, 0xFFFF0000, EncodingFormat.VV_UI6)
        self._add_instruction("vsrlni_w_d", Opcode.VSRLNI_W_D, 0x73410000, 0xFFFF0000, EncodingFormat.VV_UI6)
        self._add_instruction("vsrani_w_d", Opcode.VSRANI_W_D, 0x73590000, 0xFFFF0000, EncodingFormat.VV_UI6)
        self._add_instruction("vsrlrni_w_d", Opcode.VSRLRNI_W_D, 0x73450000, 0xFFFF0000, EncodingFormat.VV_UI6)
        self._add_instruction("vsrarni_w_d", Opcode.VSRARNI_W_D, 0x735D0000, 0xFFFF0000, EncodingFormat.VV_UI6)
        self._add_instruction("vssrlni_w_d", Opcode.VSSRLNI_W_D, 0x73490000, 0xFFFF0000, EncodingFormat.VV_UI6)
        self._add_instruction("vssrani_w_d", Opcode.VSSRANI_W_D, 0x73610000, 0xFFFF0000, EncodingFormat.VV_UI6)
        self._add_instruction("vssrlni_wu_d", Opcode.VSSRLNI_WU_D, 0x734D0000, 0xFFFF0000, EncodingFormat.VV_UI6)
        self._add_instruction("vssrani_wu_d", Opcode.VSSRANI_WU_D, 0x73650000, 0xFFFF0000, EncodingFormat.VV_UI6)
        self._add_instruction("vssrlrni_w_d", Opcode.VSSRLRNI_W_D, 0x73510000, 0xFFFF0000, EncodingFormat.VV_UI6)
        self._add_instruction("vssrarni_w_d", Opcode.VSSRARNI_W_D, 0x73690000, 0xFFFF0000, EncodingFormat.VV_UI6)
        self._add_instruction("vssrlrni_wu_d", Opcode.VSSRLRNI_WU_D, 0x73550000, 0xFFFF0000, EncodingFormat.VV_UI6)
        self._add_instruction("vssrarni_wu_d", Opcode.VSSRARNI_WU_D, 0x736D0000, 0xFFFF0000, EncodingFormat.VV_UI6)
        self._add_instruction("vbitclri_d", Opcode.VBITCLRI_D, 0x73110000, 0xFFFF0000, EncodingFormat.VV_UI6)
        self._add_instruction("vbitseti_d", Opcode.VBITSETI_D, 0x73150000, 0xFFFF0000, EncodingFormat.VV_UI6)
        self._add_instruction("vbitrevi_d", Opcode.VBITREVI_D, 0x73190000, 0xFFFF0000, EncodingFormat.VV_UI6)
        self._add_instruction("xvsat_d", Opcode.XVSAT_D, 0x77250000, 0xFFFF0000, EncodingFormat.VV_UI6)
        self._add_instruction("xvsat_du", Opcode.XVSAT_DU, 0x77290000, 0xFFFF0000, EncodingFormat.VV_UI6)
        self._add_instruction("xvslli_d", Opcode.XVSLLI_D, 0x772D0000, 0xFFFF0000, EncodingFormat.VV_UI6)
        self._add_instruction("xvsrli_d", Opcode.XVSRLI_D, 0x77310000, 0xFFFF0000, EncodingFormat.VV_UI6)
        self._add_instruction("xvsrai_d", Opcode.XVSRAI_D, 0x77350000, 0xFFFF0000, EncodingFormat.VV_UI6)
        self._add_instruction("xvrotri_d", Opcode.XVROTRI_D, 0x76A10000, 0xFFFF0000, EncodingFormat.VV_UI6)
        self._add_instruction("xvsrlri_d", Opcode.XVSRLRI_D, 0x76A50000, 0xFFFF0000, EncodingFormat.VV_UI6)
        self._add_instruction("xvsrari_d", Opcode.XVSRARI_D, 0x76A90000, 0xFFFF0000, EncodingFormat.VV_UI6)
        self._add_instruction("xvsrlni_w_d", Opcode.XVSRLNI_W_D, 0x77410000, 0xFFFF0000, EncodingFormat.VV_UI6)
        self._add_instruction("xvsrani_w_d", Opcode.XVSRANI_W_D, 0x77590000, 0xFFFF0000, EncodingFormat.VV_UI6)
        self._add_instruction("xvsrlrni_w_d", Opcode.XVSRLRNI_W_D, 0x77450000, 0xFFFF0000, EncodingFormat.VV_UI6)
        self._add_instruction("xvsrarni_w_d", Opcode.XVSRARNI_W_D, 0x775D0000, 0xFFFF0000, EncodingFormat.VV_UI6)
        self._add_instruction("xvssrlni_w_d", Opcode.XVSSRLNI_W_D, 0x77490000, 0xFFFF0000, EncodingFormat.VV_UI6)
        self._add_instruction("xvssrani_w_d", Opcode.XVSSRANI_W_D, 0x77610000, 0xFFFF0000, EncodingFormat.VV_UI6)
        self._add_instruction("xvssrlni_wu_d", Opcode.XVSSRLNI_WU_D, 0x774D0000, 0xFFFF0000, EncodingFormat.VV_UI6)
        self._add_instruction("xvssrani_wu_d", Opcode.XVSSRANI_WU_D, 0x77650000, 0xFFFF0000, EncodingFormat.VV_UI6)
        self._add_instruction("xvssrlrni_w_d", Opcode.XVSSRLRNI_W_D, 0x77510000, 0xFFFF0000, EncodingFormat.VV_UI6)
        self._add_instruction("xvssrarni_w_d", Opcode.XVSSRARNI_W_D, 0x77690000, 0xFFFF0000, EncodingFormat.VV_UI6)
        self._add_instruction("xvssrlrni_wu_d", Opcode.XVSSRLRNI_WU_D, 0x77550000, 0xFFFF0000, EncodingFormat.VV_UI6)
        self._add_instruction("xvssrarni_wu_d", Opcode.XVSSRARNI_WU_D, 0x776D0000, 0xFFFF0000, EncodingFormat.VV_UI6)
        self._add_instruction("xvbitclri_d", Opcode.XVBITCLRI_D, 0x77110000, 0xFFFF0000, EncodingFormat.VV_UI6)
        self._add_instruction("xvbitseti_d", Opcode.XVBITSETI_D, 0x77150000, 0xFFFF0000, EncodingFormat.VV_UI6)
        self._add_instruction("xvbitrevi_d", Opcode.XVBITREVI_D, 0x77190000, 0xFFFF0000, EncodingFormat.VV_UI6)

        # VV_UI7 format instructions
        self._add_instruction("vsrlni_d_q", Opcode.VSRLNI_D_Q, 0x73420000, 0xFFFE0000, EncodingFormat.VV_UI7)
        self._add_instruction("vsrani_d_q", Opcode.VSRANI_D_Q, 0x735A0000, 0xFFFE0000, EncodingFormat.VV_UI7)
        self._add_instruction("vsrlrni_d_q", Opcode.VSRLRNI_D_Q, 0x73460000, 0xFFFE0000, EncodingFormat.VV_UI7)
        self._add_instruction("vsrarni_d_q", Opcode.VSRARNI_D_Q, 0x735E0000, 0xFFFE0000, EncodingFormat.VV_UI7)
        self._add_instruction("vssrlni_d_q", Opcode.VSSRLNI_D_Q, 0x734A0000, 0xFFFE0000, EncodingFormat.VV_UI7)
        self._add_instruction("vssrani_d_q", Opcode.VSSRANI_D_Q, 0x73620000, 0xFFFE0000, EncodingFormat.VV_UI7)
        self._add_instruction("vssrlni_du_q", Opcode.VSSRLNI_DU_Q, 0x734E0000, 0xFFFE0000, EncodingFormat.VV_UI7)
        self._add_instruction("vssrani_du_q", Opcode.VSSRANI_DU_Q, 0x73660000, 0xFFFE0000, EncodingFormat.VV_UI7)
        self._add_instruction("vssrlrni_d_q", Opcode.VSSRLRNI_D_Q, 0x73520000, 0xFFFE0000, EncodingFormat.VV_UI7)
        self._add_instruction("vssrarni_d_q", Opcode.VSSRARNI_D_Q, 0x736A0000, 0xFFFE0000, EncodingFormat.VV_UI7)
        self._add_instruction("vssrlrni_du_q", Opcode.VSSRLRNI_DU_Q, 0x73560000, 0xFFFE0000, EncodingFormat.VV_UI7)
        self._add_instruction("vssrarni_du_q", Opcode.VSSRARNI_DU_Q, 0x736E0000, 0xFFFE0000, EncodingFormat.VV_UI7)
        self._add_instruction("xvsrlni_d_q", Opcode.XVSRLNI_D_Q, 0x77420000, 0xFFFE0000, EncodingFormat.VV_UI7)
        self._add_instruction("xvsrani_d_q", Opcode.XVSRANI_D_Q, 0x775A0000, 0xFFFE0000, EncodingFormat.VV_UI7)
        self._add_instruction("xvsrlrni_d_q", Opcode.XVSRLRNI_D_Q, 0x77460000, 0xFFFE0000, EncodingFormat.VV_UI7)
        self._add_instruction("xvsrarni_d_q", Opcode.XVSRARNI_D_Q, 0x775E0000, 0xFFFE0000, EncodingFormat.VV_UI7)
        self._add_instruction("xvssrlni_d_q", Opcode.XVSSRLNI_D_Q, 0x774A0000, 0xFFFE0000, EncodingFormat.VV_UI7)
        self._add_instruction("xvssrani_d_q", Opcode.XVSSRANI_D_Q, 0x77620000, 0xFFFE0000, EncodingFormat.VV_UI7)
        self._add_instruction("xvssrlni_du_q", Opcode.XVSSRLNI_DU_Q, 0x774E0000, 0xFFFE0000, EncodingFormat.VV_UI7)
        self._add_instruction("xvssrani_du_q", Opcode.XVSSRANI_DU_Q, 0x77660000, 0xFFFE0000, EncodingFormat.VV_UI7)
        self._add_instruction("xvssrlrni_d_q", Opcode.XVSSRLRNI_D_Q, 0x77520000, 0xFFFE0000, EncodingFormat.VV_UI7)
        self._add_instruction("xvssrarni_d_q", Opcode.XVSSRARNI_D_Q, 0x776A0000, 0xFFFE0000, EncodingFormat.VV_UI7)
        self._add_instruction("xvssrlrni_du_q", Opcode.XVSSRLRNI_DU_Q, 0x77560000, 0xFFFE0000, EncodingFormat.VV_UI7)
        self._add_instruction("xvssrarni_du_q", Opcode.XVSSRARNI_DU_Q, 0x776E0000, 0xFFFE0000, EncodingFormat.VV_UI7)

        # VV_UI8 format instructions
        self._add_instruction("vandi_b", Opcode.VANDI_B, 0x73D00000, 0xFFFC0000, EncodingFormat.VV_UI8)
        self._add_instruction("vori_b", Opcode.VORI_B, 0x73D40000, 0xFFFC0000, EncodingFormat.VV_UI8)
        self._add_instruction("vxori_b", Opcode.VXORI_B, 0x73D80000, 0xFFFC0000, EncodingFormat.VV_UI8)
        self._add_instruction("vnori_b", Opcode.VNORI_B, 0x73DC0000, 0xFFFC0000, EncodingFormat.VV_UI8)
        self._add_instruction("vbitseli_b", Opcode.VBITSELI_B, 0x73C40000, 0xFFFC0000, EncodingFormat.VV_UI8)
        self._add_instruction("vshuf4i_b", Opcode.VSHUF4I_B, 0x73900000, 0xFFFC0000, EncodingFormat.VV_UI8)
        self._add_instruction("vshuf4i_h", Opcode.VSHUF4I_H, 0x73940000, 0xFFFC0000, EncodingFormat.VV_UI8)
        self._add_instruction("vshuf4i_w", Opcode.VSHUF4I_W, 0x73980000, 0xFFFC0000, EncodingFormat.VV_UI8)
        self._add_instruction("vshuf4i_d", Opcode.VSHUF4I_D, 0x739C0000, 0xFFFC0000, EncodingFormat.VV_UI8)
        self._add_instruction("vpermi_w", Opcode.VPERMI_W, 0x73E40000, 0xFFFC0000, EncodingFormat.VV_UI8)
        self._add_instruction("vextrins_d", Opcode.VEXTRINS_D, 0x73800000, 0xFFFC0000, EncodingFormat.VV_UI8)
        self._add_instruction("vextrins_w", Opcode.VEXTRINS_W, 0x73840000, 0xFFFC0000, EncodingFormat.VV_UI8)
        self._add_instruction("vextrins_h", Opcode.VEXTRINS_H, 0x73880000, 0xFFFC0000, EncodingFormat.VV_UI8)
        self._add_instruction("vextrins_b", Opcode.VEXTRINS_B, 0x738C0000, 0xFFFC0000, EncodingFormat.VV_UI8)
        self._add_instruction("xvandi_b", Opcode.XVANDI_B, 0x77D00000, 0xFFFC0000, EncodingFormat.VV_UI8)
        self._add_instruction("xvori_b", Opcode.XVORI_B, 0x77D40000, 0xFFFC0000, EncodingFormat.VV_UI8)
        self._add_instruction("xvxori_b", Opcode.XVXORI_B, 0x77D80000, 0xFFFC0000, EncodingFormat.VV_UI8)
        self._add_instruction("xvnori_b", Opcode.XVNORI_B, 0x77DC0000, 0xFFFC0000, EncodingFormat.VV_UI8)
        self._add_instruction("xvbitseli_b", Opcode.XVBITSELI_B, 0x77C40000, 0xFFFC0000, EncodingFormat.VV_UI8)
        self._add_instruction("xvshuf4i_b", Opcode.XVSHUF4I_B, 0x77900000, 0xFFFC0000, EncodingFormat.VV_UI8)
        self._add_instruction("xvshuf4i_h", Opcode.XVSHUF4I_H, 0x77940000, 0xFFFC0000, EncodingFormat.VV_UI8)
        self._add_instruction("xvshuf4i_w", Opcode.XVSHUF4I_W, 0x77980000, 0xFFFC0000, EncodingFormat.VV_UI8)
        self._add_instruction("xvshuf4i_d", Opcode.XVSHUF4I_D, 0x779C0000, 0xFFFC0000, EncodingFormat.VV_UI8)
        self._add_instruction("xvpermi_w", Opcode.XVPERMI_W, 0x77E40000, 0xFFFC0000, EncodingFormat.VV_UI8)
        self._add_instruction("xvpermi_d", Opcode.XVPERMI_D, 0x77E80000, 0xFFFC0000, EncodingFormat.VV_UI8)
        self._add_instruction("xvpermi_q", Opcode.XVPERMI_Q, 0x77EC0000, 0xFFFC0000, EncodingFormat.VV_UI8)
        self._add_instruction("xvextrins_d", Opcode.XVEXTRINS_D, 0x77800000, 0xFFFC0000, EncodingFormat.VV_UI8)
        self._add_instruction("xvextrins_w", Opcode.XVEXTRINS_W, 0x77840000, 0xFFFC0000, EncodingFormat.VV_UI8)
        self._add_instruction("xvextrins_h", Opcode.XVEXTRINS_H, 0x77880000, 0xFFFC0000, EncodingFormat.VV_UI8)
        self._add_instruction("xvextrins_b", Opcode.XVEXTRINS_B, 0x778C0000, 0xFFFC0000, EncodingFormat.VV_UI8)

        # VVR format instructions
        self._add_instruction("vreplve_b", Opcode.VREPLVE_B, 0x71220000, 0xFFFF8000, EncodingFormat.VVR)
        self._add_instruction("vreplve_h", Opcode.VREPLVE_H, 0x71228000, 0xFFFF8000, EncodingFormat.VVR)
        self._add_instruction("vreplve_w", Opcode.VREPLVE_W, 0x71230000, 0xFFFF8000, EncodingFormat.VVR)
        self._add_instruction("vreplve_d", Opcode.VREPLVE_D, 0x71238000, 0xFFFF8000, EncodingFormat.VVR)
        self._add_instruction("xvreplve_b", Opcode.XVREPLVE_B, 0x75220000, 0xFFFF8000, EncodingFormat.VVR)
        self._add_instruction("xvreplve_h", Opcode.XVREPLVE_H, 0x75228000, 0xFFFF8000, EncodingFormat.VVR)
        self._add_instruction("xvreplve_w", Opcode.XVREPLVE_W, 0x75230000, 0xFFFF8000, EncodingFormat.VVR)
        self._add_instruction("xvreplve_d", Opcode.XVREPLVE_D, 0x75238000, 0xFFFF8000, EncodingFormat.VVR)

        # VVV format instructions
        self._add_instruction("vadd_b", Opcode.VADD_B, 0x700A0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vadd_h", Opcode.VADD_H, 0x700A8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vadd_w", Opcode.VADD_W, 0x700B0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vadd_d", Opcode.VADD_D, 0x700B8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vadd_q", Opcode.VADD_Q, 0x712D0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsub_b", Opcode.VSUB_B, 0x700C0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsub_h", Opcode.VSUB_H, 0x700C8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsub_w", Opcode.VSUB_W, 0x700D0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsub_d", Opcode.VSUB_D, 0x700D8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsub_q", Opcode.VSUB_Q, 0x712D8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsadd_b", Opcode.VSADD_B, 0x70460000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsadd_h", Opcode.VSADD_H, 0x70468000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsadd_w", Opcode.VSADD_W, 0x70470000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsadd_d", Opcode.VSADD_D, 0x70478000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsadd_bu", Opcode.VSADD_BU, 0x704A0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsadd_hu", Opcode.VSADD_HU, 0x704A8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsadd_wu", Opcode.VSADD_WU, 0x704B0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsadd_du", Opcode.VSADD_DU, 0x704B8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vssub_b", Opcode.VSSUB_B, 0x70480000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vssub_h", Opcode.VSSUB_H, 0x70488000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vssub_w", Opcode.VSSUB_W, 0x70490000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vssub_d", Opcode.VSSUB_D, 0x70498000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vssub_bu", Opcode.VSSUB_BU, 0x704C0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vssub_hu", Opcode.VSSUB_HU, 0x704C8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vssub_wu", Opcode.VSSUB_WU, 0x704D0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vssub_du", Opcode.VSSUB_DU, 0x704D8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vhaddw_h_b", Opcode.VHADDW_H_B, 0x70540000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vhaddw_w_h", Opcode.VHADDW_W_H, 0x70548000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vhaddw_d_w", Opcode.VHADDW_D_W, 0x70550000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vhaddw_q_d", Opcode.VHADDW_Q_D, 0x70558000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vhaddw_hu_bu", Opcode.VHADDW_HU_BU, 0x70580000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vhaddw_wu_hu", Opcode.VHADDW_WU_HU, 0x70588000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vhaddw_du_wu", Opcode.VHADDW_DU_WU, 0x70590000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vhaddw_qu_du", Opcode.VHADDW_QU_DU, 0x70598000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vhsubw_h_b", Opcode.VHSUBW_H_B, 0x70560000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vhsubw_w_h", Opcode.VHSUBW_W_H, 0x70568000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vhsubw_d_w", Opcode.VHSUBW_D_W, 0x70570000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vhsubw_q_d", Opcode.VHSUBW_Q_D, 0x70578000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vhsubw_hu_bu", Opcode.VHSUBW_HU_BU, 0x705A0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vhsubw_wu_hu", Opcode.VHSUBW_WU_HU, 0x705A8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vhsubw_du_wu", Opcode.VHSUBW_DU_WU, 0x705B0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vhsubw_qu_du", Opcode.VHSUBW_QU_DU, 0x705B8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vaddwev_h_b", Opcode.VADDWEV_H_B, 0x701E0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vaddwev_w_h", Opcode.VADDWEV_W_H, 0x701E8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vaddwev_d_w", Opcode.VADDWEV_D_W, 0x701F0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vaddwev_q_d", Opcode.VADDWEV_Q_D, 0x701F8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vaddwod_h_b", Opcode.VADDWOD_H_B, 0x70220000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vaddwod_w_h", Opcode.VADDWOD_W_H, 0x70228000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vaddwod_d_w", Opcode.VADDWOD_D_W, 0x70230000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vaddwod_q_d", Opcode.VADDWOD_Q_D, 0x70238000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsubwev_h_b", Opcode.VSUBWEV_H_B, 0x70200000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsubwev_w_h", Opcode.VSUBWEV_W_H, 0x70208000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsubwev_d_w", Opcode.VSUBWEV_D_W, 0x70210000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsubwev_q_d", Opcode.VSUBWEV_Q_D, 0x70218000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsubwod_h_b", Opcode.VSUBWOD_H_B, 0x70240000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsubwod_w_h", Opcode.VSUBWOD_W_H, 0x70248000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsubwod_d_w", Opcode.VSUBWOD_D_W, 0x70250000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsubwod_q_d", Opcode.VSUBWOD_Q_D, 0x70258000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vaddwev_h_bu", Opcode.VADDWEV_H_BU, 0x702E0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vaddwev_w_hu", Opcode.VADDWEV_W_HU, 0x702E8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vaddwev_d_wu", Opcode.VADDWEV_D_WU, 0x702F0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vaddwev_q_du", Opcode.VADDWEV_Q_DU, 0x702F8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vaddwod_h_bu", Opcode.VADDWOD_H_BU, 0x70320000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vaddwod_w_hu", Opcode.VADDWOD_W_HU, 0x70328000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vaddwod_d_wu", Opcode.VADDWOD_D_WU, 0x70330000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vaddwod_q_du", Opcode.VADDWOD_Q_DU, 0x70338000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsubwev_h_bu", Opcode.VSUBWEV_H_BU, 0x70300000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsubwev_w_hu", Opcode.VSUBWEV_W_HU, 0x70308000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsubwev_d_wu", Opcode.VSUBWEV_D_WU, 0x70310000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsubwev_q_du", Opcode.VSUBWEV_Q_DU, 0x70318000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsubwod_h_bu", Opcode.VSUBWOD_H_BU, 0x70340000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsubwod_w_hu", Opcode.VSUBWOD_W_HU, 0x70348000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsubwod_d_wu", Opcode.VSUBWOD_D_WU, 0x70350000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsubwod_q_du", Opcode.VSUBWOD_Q_DU, 0x70358000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vaddwev_h_bu_b", Opcode.VADDWEV_H_BU_B, 0x703E0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vaddwev_w_hu_h", Opcode.VADDWEV_W_HU_H, 0x703E8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vaddwev_d_wu_w", Opcode.VADDWEV_D_WU_W, 0x703F0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vaddwev_q_du_d", Opcode.VADDWEV_Q_DU_D, 0x703F8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vaddwod_h_bu_b", Opcode.VADDWOD_H_BU_B, 0x70400000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vaddwod_w_hu_h", Opcode.VADDWOD_W_HU_H, 0x70408000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vaddwod_d_wu_w", Opcode.VADDWOD_D_WU_W, 0x70410000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vaddwod_q_du_d", Opcode.VADDWOD_Q_DU_D, 0x70418000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vavg_b", Opcode.VAVG_B, 0x70640000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vavg_h", Opcode.VAVG_H, 0x70648000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vavg_w", Opcode.VAVG_W, 0x70650000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vavg_d", Opcode.VAVG_D, 0x70658000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vavg_bu", Opcode.VAVG_BU, 0x70660000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vavg_hu", Opcode.VAVG_HU, 0x70668000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vavg_wu", Opcode.VAVG_WU, 0x70670000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vavg_du", Opcode.VAVG_DU, 0x70678000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vavgr_b", Opcode.VAVGR_B, 0x70680000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vavgr_h", Opcode.VAVGR_H, 0x70688000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vavgr_w", Opcode.VAVGR_W, 0x70690000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vavgr_d", Opcode.VAVGR_D, 0x70698000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vavgr_bu", Opcode.VAVGR_BU, 0x706A0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vavgr_hu", Opcode.VAVGR_HU, 0x706A8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vavgr_wu", Opcode.VAVGR_WU, 0x706B0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vavgr_du", Opcode.VAVGR_DU, 0x706B8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vabsd_b", Opcode.VABSD_B, 0x70600000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vabsd_h", Opcode.VABSD_H, 0x70608000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vabsd_w", Opcode.VABSD_W, 0x70610000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vabsd_d", Opcode.VABSD_D, 0x70618000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vabsd_bu", Opcode.VABSD_BU, 0x70620000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vabsd_hu", Opcode.VABSD_HU, 0x70628000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vabsd_wu", Opcode.VABSD_WU, 0x70630000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vabsd_du", Opcode.VABSD_DU, 0x70638000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vadda_b", Opcode.VADDA_B, 0x705C0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vadda_h", Opcode.VADDA_H, 0x705C8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vadda_w", Opcode.VADDA_W, 0x705D0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vadda_d", Opcode.VADDA_D, 0x705D8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmax_b", Opcode.VMAX_B, 0x70700000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmax_h", Opcode.VMAX_H, 0x70708000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmax_w", Opcode.VMAX_W, 0x70710000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmax_d", Opcode.VMAX_D, 0x70718000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmax_bu", Opcode.VMAX_BU, 0x70740000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmax_hu", Opcode.VMAX_HU, 0x70748000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmax_wu", Opcode.VMAX_WU, 0x70750000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmax_du", Opcode.VMAX_DU, 0x70758000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmin_b", Opcode.VMIN_B, 0x70720000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmin_h", Opcode.VMIN_H, 0x70728000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmin_w", Opcode.VMIN_W, 0x70730000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmin_d", Opcode.VMIN_D, 0x70738000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmin_bu", Opcode.VMIN_BU, 0x70760000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmin_hu", Opcode.VMIN_HU, 0x70768000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmin_wu", Opcode.VMIN_WU, 0x70770000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmin_du", Opcode.VMIN_DU, 0x70778000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmul_b", Opcode.VMUL_B, 0x70840000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmul_h", Opcode.VMUL_H, 0x70848000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmul_w", Opcode.VMUL_W, 0x70850000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmul_d", Opcode.VMUL_D, 0x70858000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmuh_b", Opcode.VMUH_B, 0x70860000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmuh_h", Opcode.VMUH_H, 0x70868000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmuh_w", Opcode.VMUH_W, 0x70870000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmuh_d", Opcode.VMUH_D, 0x70878000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmuh_bu", Opcode.VMUH_BU, 0x70880000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmuh_hu", Opcode.VMUH_HU, 0x70888000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmuh_wu", Opcode.VMUH_WU, 0x70890000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmuh_du", Opcode.VMUH_DU, 0x70898000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmulwev_h_b", Opcode.VMULWEV_H_B, 0x70900000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmulwev_w_h", Opcode.VMULWEV_W_H, 0x70908000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmulwev_d_w", Opcode.VMULWEV_D_W, 0x70910000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmulwev_q_d", Opcode.VMULWEV_Q_D, 0x70918000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmulwod_h_b", Opcode.VMULWOD_H_B, 0x70920000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmulwod_w_h", Opcode.VMULWOD_W_H, 0x70928000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmulwod_d_w", Opcode.VMULWOD_D_W, 0x70930000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmulwod_q_d", Opcode.VMULWOD_Q_D, 0x70938000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmulwev_h_bu", Opcode.VMULWEV_H_BU, 0x70980000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmulwev_w_hu", Opcode.VMULWEV_W_HU, 0x70988000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmulwev_d_wu", Opcode.VMULWEV_D_WU, 0x70990000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmulwev_q_du", Opcode.VMULWEV_Q_DU, 0x70998000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmulwod_h_bu", Opcode.VMULWOD_H_BU, 0x709A0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmulwod_w_hu", Opcode.VMULWOD_W_HU, 0x709A8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmulwod_d_wu", Opcode.VMULWOD_D_WU, 0x709B0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmulwod_q_du", Opcode.VMULWOD_Q_DU, 0x709B8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmulwev_h_bu_b", Opcode.VMULWEV_H_BU_B, 0x70A00000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmulwev_w_hu_h", Opcode.VMULWEV_W_HU_H, 0x70A08000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmulwev_d_wu_w", Opcode.VMULWEV_D_WU_W, 0x70A10000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmulwev_q_du_d", Opcode.VMULWEV_Q_DU_D, 0x70A18000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmulwod_h_bu_b", Opcode.VMULWOD_H_BU_B, 0x70A20000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmulwod_w_hu_h", Opcode.VMULWOD_W_HU_H, 0x70A28000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmulwod_d_wu_w", Opcode.VMULWOD_D_WU_W, 0x70A30000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmulwod_q_du_d", Opcode.VMULWOD_Q_DU_D, 0x70A38000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmadd_b", Opcode.VMADD_B, 0x70A80000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmadd_h", Opcode.VMADD_H, 0x70A88000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmadd_w", Opcode.VMADD_W, 0x70A90000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmadd_d", Opcode.VMADD_D, 0x70A98000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmsub_b", Opcode.VMSUB_B, 0x70AA0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmsub_h", Opcode.VMSUB_H, 0x70AA8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmsub_w", Opcode.VMSUB_W, 0x70AB0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmsub_d", Opcode.VMSUB_D, 0x70AB8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmaddwev_h_b", Opcode.VMADDWEV_H_B, 0x70AC0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmaddwev_w_h", Opcode.VMADDWEV_W_H, 0x70AC8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmaddwev_d_w", Opcode.VMADDWEV_D_W, 0x70AD0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmaddwev_q_d", Opcode.VMADDWEV_Q_D, 0x70AD8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmaddwod_h_b", Opcode.VMADDWOD_H_B, 0x70AE0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmaddwod_w_h", Opcode.VMADDWOD_W_H, 0x70AE8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmaddwod_d_w", Opcode.VMADDWOD_D_W, 0x70AF0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmaddwod_q_d", Opcode.VMADDWOD_Q_D, 0x70AF8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmaddwev_h_bu", Opcode.VMADDWEV_H_BU, 0x70B40000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmaddwev_w_hu", Opcode.VMADDWEV_W_HU, 0x70B48000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmaddwev_d_wu", Opcode.VMADDWEV_D_WU, 0x70B50000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmaddwev_q_du", Opcode.VMADDWEV_Q_DU, 0x70B58000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmaddwod_h_bu", Opcode.VMADDWOD_H_BU, 0x70B60000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmaddwod_w_hu", Opcode.VMADDWOD_W_HU, 0x70B68000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmaddwod_d_wu", Opcode.VMADDWOD_D_WU, 0x70B70000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmaddwod_q_du", Opcode.VMADDWOD_Q_DU, 0x70B78000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmaddwev_h_bu_b", Opcode.VMADDWEV_H_BU_B, 0x70BC0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmaddwev_w_hu_h", Opcode.VMADDWEV_W_HU_H, 0x70BC8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmaddwev_d_wu_w", Opcode.VMADDWEV_D_WU_W, 0x70BD0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmaddwev_q_du_d", Opcode.VMADDWEV_Q_DU_D, 0x70BD8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmaddwod_h_bu_b", Opcode.VMADDWOD_H_BU_B, 0x70BE0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmaddwod_w_hu_h", Opcode.VMADDWOD_W_HU_H, 0x70BE8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmaddwod_d_wu_w", Opcode.VMADDWOD_D_WU_W, 0x70BF0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmaddwod_q_du_d", Opcode.VMADDWOD_Q_DU_D, 0x70BF8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vdiv_b", Opcode.VDIV_B, 0x70E00000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vdiv_h", Opcode.VDIV_H, 0x70E08000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vdiv_w", Opcode.VDIV_W, 0x70E10000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vdiv_d", Opcode.VDIV_D, 0x70E18000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vdiv_bu", Opcode.VDIV_BU, 0x70E40000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vdiv_hu", Opcode.VDIV_HU, 0x70E48000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vdiv_wu", Opcode.VDIV_WU, 0x70E50000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vdiv_du", Opcode.VDIV_DU, 0x70E58000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmod_b", Opcode.VMOD_B, 0x70E20000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmod_h", Opcode.VMOD_H, 0x70E28000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmod_w", Opcode.VMOD_W, 0x70E30000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmod_d", Opcode.VMOD_D, 0x70E38000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmod_bu", Opcode.VMOD_BU, 0x70E60000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmod_hu", Opcode.VMOD_HU, 0x70E68000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmod_wu", Opcode.VMOD_WU, 0x70E70000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vmod_du", Opcode.VMOD_DU, 0x70E78000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsigncov_b", Opcode.VSIGNCOV_B, 0x712E0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsigncov_h", Opcode.VSIGNCOV_H, 0x712E8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsigncov_w", Opcode.VSIGNCOV_W, 0x712F0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsigncov_d", Opcode.VSIGNCOV_D, 0x712F8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vand_v", Opcode.VAND_V, 0x71260000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vor_v", Opcode.VOR_V, 0x71268000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vxor_v", Opcode.VXOR_V, 0x71270000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vnor_v", Opcode.VNOR_V, 0x71278000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vandn_v", Opcode.VANDN_V, 0x71280000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vorn_v", Opcode.VORN_V, 0x71288000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsll_b", Opcode.VSLL_B, 0x70E80000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsll_h", Opcode.VSLL_H, 0x70E88000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsll_w", Opcode.VSLL_W, 0x70E90000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsll_d", Opcode.VSLL_D, 0x70E98000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsrl_b", Opcode.VSRL_B, 0x70EA0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsrl_h", Opcode.VSRL_H, 0x70EA8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsrl_w", Opcode.VSRL_W, 0x70EB0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsrl_d", Opcode.VSRL_D, 0x70EB8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsra_b", Opcode.VSRA_B, 0x70EC0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsra_h", Opcode.VSRA_H, 0x70EC8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsra_w", Opcode.VSRA_W, 0x70ED0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsra_d", Opcode.VSRA_D, 0x70ED8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vrotr_b", Opcode.VROTR_B, 0x70EE0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vrotr_h", Opcode.VROTR_H, 0x70EE8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vrotr_w", Opcode.VROTR_W, 0x70EF0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vrotr_d", Opcode.VROTR_D, 0x70EF8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsrlr_b", Opcode.VSRLR_B, 0x70F00000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsrlr_h", Opcode.VSRLR_H, 0x70F08000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsrlr_w", Opcode.VSRLR_W, 0x70F10000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsrlr_d", Opcode.VSRLR_D, 0x70F18000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsrar_b", Opcode.VSRAR_B, 0x70F20000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsrar_h", Opcode.VSRAR_H, 0x70F28000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsrar_w", Opcode.VSRAR_W, 0x70F30000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsrar_d", Opcode.VSRAR_D, 0x70F38000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsrln_b_h", Opcode.VSRLN_B_H, 0x70F48000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsrln_h_w", Opcode.VSRLN_H_W, 0x70F50000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsrln_w_d", Opcode.VSRLN_W_D, 0x70F58000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsran_b_h", Opcode.VSRAN_B_H, 0x70F68000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsran_h_w", Opcode.VSRAN_H_W, 0x70F70000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsran_w_d", Opcode.VSRAN_W_D, 0x70F78000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsrlrn_b_h", Opcode.VSRLRN_B_H, 0x70F88000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsrlrn_h_w", Opcode.VSRLRN_H_W, 0x70F90000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsrlrn_w_d", Opcode.VSRLRN_W_D, 0x70F98000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsrarn_b_h", Opcode.VSRARN_B_H, 0x70FA8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsrarn_h_w", Opcode.VSRARN_H_W, 0x70FB0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsrarn_w_d", Opcode.VSRARN_W_D, 0x70FB8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vssrln_b_h", Opcode.VSSRLN_B_H, 0x70FC8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vssrln_h_w", Opcode.VSSRLN_H_W, 0x70FD0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vssrln_w_d", Opcode.VSSRLN_W_D, 0x70FD8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vssran_b_h", Opcode.VSSRAN_B_H, 0x70FE8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vssran_h_w", Opcode.VSSRAN_H_W, 0x70FF0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vssran_w_d", Opcode.VSSRAN_W_D, 0x70FF8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vssrln_bu_h", Opcode.VSSRLN_BU_H, 0x71048000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vssrln_hu_w", Opcode.VSSRLN_HU_W, 0x71050000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vssrln_wu_d", Opcode.VSSRLN_WU_D, 0x71058000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vssran_bu_h", Opcode.VSSRAN_BU_H, 0x71068000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vssran_hu_w", Opcode.VSSRAN_HU_W, 0x71070000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vssran_wu_d", Opcode.VSSRAN_WU_D, 0x71078000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vssrlrn_b_h", Opcode.VSSRLRN_B_H, 0x71008000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vssrlrn_h_w", Opcode.VSSRLRN_H_W, 0x71010000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vssrlrn_w_d", Opcode.VSSRLRN_W_D, 0x71018000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vssrarn_b_h", Opcode.VSSRARN_B_H, 0x71028000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vssrarn_h_w", Opcode.VSSRARN_H_W, 0x71030000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vssrarn_w_d", Opcode.VSSRARN_W_D, 0x71038000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vssrlrn_bu_h", Opcode.VSSRLRN_BU_H, 0x71088000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vssrlrn_hu_w", Opcode.VSSRLRN_HU_W, 0x71090000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vssrlrn_wu_d", Opcode.VSSRLRN_WU_D, 0x71098000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vssrarn_bu_h", Opcode.VSSRARN_BU_H, 0x710A8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vssrarn_hu_w", Opcode.VSSRARN_HU_W, 0x710B0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vssrarn_wu_d", Opcode.VSSRARN_WU_D, 0x710B8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vbitclr_b", Opcode.VBITCLR_B, 0x710C0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vbitclr_h", Opcode.VBITCLR_H, 0x710C8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vbitclr_w", Opcode.VBITCLR_W, 0x710D0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vbitclr_d", Opcode.VBITCLR_D, 0x710D8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vbitset_b", Opcode.VBITSET_B, 0x710E0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vbitset_h", Opcode.VBITSET_H, 0x710E8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vbitset_w", Opcode.VBITSET_W, 0x710F0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vbitset_d", Opcode.VBITSET_D, 0x710F8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vbitrev_b", Opcode.VBITREV_B, 0x71100000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vbitrev_h", Opcode.VBITREV_H, 0x71108000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vbitrev_w", Opcode.VBITREV_W, 0x71110000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vbitrev_d", Opcode.VBITREV_D, 0x71118000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vfrstp_b", Opcode.VFRSTP_B, 0x712B0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vfrstp_h", Opcode.VFRSTP_H, 0x712B8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vfadd_s", Opcode.VFADD_S, 0x71308000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vfadd_d", Opcode.VFADD_D, 0x71310000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vfsub_s", Opcode.VFSUB_S, 0x71328000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vfsub_d", Opcode.VFSUB_D, 0x71330000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vfmul_s", Opcode.VFMUL_S, 0x71388000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vfmul_d", Opcode.VFMUL_D, 0x71390000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vfdiv_s", Opcode.VFDIV_S, 0x713A8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vfdiv_d", Opcode.VFDIV_D, 0x713B0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vfmax_s", Opcode.VFMAX_S, 0x713C8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vfmax_d", Opcode.VFMAX_D, 0x713D0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vfmin_s", Opcode.VFMIN_S, 0x713E8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vfmin_d", Opcode.VFMIN_D, 0x713F0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vfmaxa_s", Opcode.VFMAXA_S, 0x71408000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vfmaxa_d", Opcode.VFMAXA_D, 0x71410000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vfmina_s", Opcode.VFMINA_S, 0x71428000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vfmina_d", Opcode.VFMINA_D, 0x71430000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vfcvt_h_s", Opcode.VFCVT_H_S, 0x71460000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vfcvt_s_d", Opcode.VFCVT_S_D, 0x71468000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vftint_w_d", Opcode.VFTINT_W_D, 0x71498000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vftintrm_w_d", Opcode.VFTINTRM_W_D, 0x714A0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vftintrp_w_d", Opcode.VFTINTRP_W_D, 0x714A8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vftintrz_w_d", Opcode.VFTINTRZ_W_D, 0x714B0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vftintrne_w_d", Opcode.VFTINTRNE_W_D, 0x714B8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vffint_s_l", Opcode.VFFINT_S_L, 0x71480000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vseq_b", Opcode.VSEQ_B, 0x70000000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vseq_h", Opcode.VSEQ_H, 0x70008000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vseq_w", Opcode.VSEQ_W, 0x70010000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vseq_d", Opcode.VSEQ_D, 0x70018000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsle_b", Opcode.VSLE_B, 0x70020000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsle_h", Opcode.VSLE_H, 0x70028000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsle_w", Opcode.VSLE_W, 0x70030000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsle_d", Opcode.VSLE_D, 0x70038000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsle_bu", Opcode.VSLE_BU, 0x70040000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsle_hu", Opcode.VSLE_HU, 0x70048000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsle_wu", Opcode.VSLE_WU, 0x70050000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vsle_du", Opcode.VSLE_DU, 0x70058000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vslt_b", Opcode.VSLT_B, 0x70060000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vslt_h", Opcode.VSLT_H, 0x70068000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vslt_w", Opcode.VSLT_W, 0x70070000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vslt_d", Opcode.VSLT_D, 0x70078000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vslt_bu", Opcode.VSLT_BU, 0x70080000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vslt_hu", Opcode.VSLT_HU, 0x70088000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vslt_wu", Opcode.VSLT_WU, 0x70090000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vslt_du", Opcode.VSLT_DU, 0x70098000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vpackev_b", Opcode.VPACKEV_B, 0x71160000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vpackev_h", Opcode.VPACKEV_H, 0x71168000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vpackev_w", Opcode.VPACKEV_W, 0x71170000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vpackev_d", Opcode.VPACKEV_D, 0x71178000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vpackod_b", Opcode.VPACKOD_B, 0x71180000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vpackod_h", Opcode.VPACKOD_H, 0x71188000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vpackod_w", Opcode.VPACKOD_W, 0x71190000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vpackod_d", Opcode.VPACKOD_D, 0x71198000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vpickev_b", Opcode.VPICKEV_B, 0x711E0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vpickev_h", Opcode.VPICKEV_H, 0x711E8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vpickev_w", Opcode.VPICKEV_W, 0x711F0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vpickev_d", Opcode.VPICKEV_D, 0x711F8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vpickod_b", Opcode.VPICKOD_B, 0x71200000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vpickod_h", Opcode.VPICKOD_H, 0x71208000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vpickod_w", Opcode.VPICKOD_W, 0x71210000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vpickod_d", Opcode.VPICKOD_D, 0x71218000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vilvl_b", Opcode.VILVL_B, 0x711A0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vilvl_h", Opcode.VILVL_H, 0x711A8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vilvl_w", Opcode.VILVL_W, 0x711B0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vilvl_d", Opcode.VILVL_D, 0x711B8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vilvh_b", Opcode.VILVH_B, 0x711C0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vilvh_h", Opcode.VILVH_H, 0x711C8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vilvh_w", Opcode.VILVH_W, 0x711D0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vilvh_d", Opcode.VILVH_D, 0x711D8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vshuf_h", Opcode.VSHUF_H, 0x717A8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vshuf_w", Opcode.VSHUF_W, 0x717B0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("vshuf_d", Opcode.VSHUF_D, 0x717B8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvadd_b", Opcode.XVADD_B, 0x740A0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvadd_h", Opcode.XVADD_H, 0x740A8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvadd_w", Opcode.XVADD_W, 0x740B0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvadd_d", Opcode.XVADD_D, 0x740B8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvadd_q", Opcode.XVADD_Q, 0x752D0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsub_b", Opcode.XVSUB_B, 0x740C0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsub_h", Opcode.XVSUB_H, 0x740C8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsub_w", Opcode.XVSUB_W, 0x740D0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsub_d", Opcode.XVSUB_D, 0x740D8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsub_q", Opcode.XVSUB_Q, 0x752D8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsadd_b", Opcode.XVSADD_B, 0x74460000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsadd_h", Opcode.XVSADD_H, 0x74468000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsadd_w", Opcode.XVSADD_W, 0x74470000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsadd_d", Opcode.XVSADD_D, 0x74478000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsadd_bu", Opcode.XVSADD_BU, 0x744A0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsadd_hu", Opcode.XVSADD_HU, 0x744A8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsadd_wu", Opcode.XVSADD_WU, 0x744B0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsadd_du", Opcode.XVSADD_DU, 0x744B8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvssub_b", Opcode.XVSSUB_B, 0x74480000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvssub_h", Opcode.XVSSUB_H, 0x74488000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvssub_w", Opcode.XVSSUB_W, 0x74490000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvssub_d", Opcode.XVSSUB_D, 0x74498000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvssub_bu", Opcode.XVSSUB_BU, 0x744C0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvssub_hu", Opcode.XVSSUB_HU, 0x744C8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvssub_wu", Opcode.XVSSUB_WU, 0x744D0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvssub_du", Opcode.XVSSUB_DU, 0x744D8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvhaddw_h_b", Opcode.XVHADDW_H_B, 0x74540000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvhaddw_w_h", Opcode.XVHADDW_W_H, 0x74548000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvhaddw_d_w", Opcode.XVHADDW_D_W, 0x74550000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvhaddw_q_d", Opcode.XVHADDW_Q_D, 0x74558000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvhaddw_hu_bu", Opcode.XVHADDW_HU_BU, 0x74580000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvhaddw_wu_hu", Opcode.XVHADDW_WU_HU, 0x74588000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvhaddw_du_wu", Opcode.XVHADDW_DU_WU, 0x74590000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvhaddw_qu_du", Opcode.XVHADDW_QU_DU, 0x74598000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvhsubw_h_b", Opcode.XVHSUBW_H_B, 0x74560000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvhsubw_w_h", Opcode.XVHSUBW_W_H, 0x74568000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvhsubw_d_w", Opcode.XVHSUBW_D_W, 0x74570000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvhsubw_q_d", Opcode.XVHSUBW_Q_D, 0x74578000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvhsubw_hu_bu", Opcode.XVHSUBW_HU_BU, 0x745A0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvhsubw_wu_hu", Opcode.XVHSUBW_WU_HU, 0x745A8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvhsubw_du_wu", Opcode.XVHSUBW_DU_WU, 0x745B0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvhsubw_qu_du", Opcode.XVHSUBW_QU_DU, 0x745B8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvaddwev_h_b", Opcode.XVADDWEV_H_B, 0x741E0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvaddwev_w_h", Opcode.XVADDWEV_W_H, 0x741E8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvaddwev_d_w", Opcode.XVADDWEV_D_W, 0x741F0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvaddwev_q_d", Opcode.XVADDWEV_Q_D, 0x741F8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvaddwod_h_b", Opcode.XVADDWOD_H_B, 0x74220000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvaddwod_w_h", Opcode.XVADDWOD_W_H, 0x74228000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvaddwod_d_w", Opcode.XVADDWOD_D_W, 0x74230000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvaddwod_q_d", Opcode.XVADDWOD_Q_D, 0x74238000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsubwev_h_b", Opcode.XVSUBWEV_H_B, 0x74200000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsubwev_w_h", Opcode.XVSUBWEV_W_H, 0x74208000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsubwev_d_w", Opcode.XVSUBWEV_D_W, 0x74210000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsubwev_q_d", Opcode.XVSUBWEV_Q_D, 0x74218000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsubwod_h_b", Opcode.XVSUBWOD_H_B, 0x74240000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsubwod_w_h", Opcode.XVSUBWOD_W_H, 0x74248000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsubwod_d_w", Opcode.XVSUBWOD_D_W, 0x74250000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsubwod_q_d", Opcode.XVSUBWOD_Q_D, 0x74258000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvaddwev_h_bu", Opcode.XVADDWEV_H_BU, 0x742E0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvaddwev_w_hu", Opcode.XVADDWEV_W_HU, 0x742E8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvaddwev_d_wu", Opcode.XVADDWEV_D_WU, 0x742F0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvaddwev_q_du", Opcode.XVADDWEV_Q_DU, 0x742F8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvaddwod_h_bu", Opcode.XVADDWOD_H_BU, 0x74320000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvaddwod_w_hu", Opcode.XVADDWOD_W_HU, 0x74328000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvaddwod_d_wu", Opcode.XVADDWOD_D_WU, 0x74330000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvaddwod_q_du", Opcode.XVADDWOD_Q_DU, 0x74338000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsubwev_h_bu", Opcode.XVSUBWEV_H_BU, 0x74300000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsubwev_w_hu", Opcode.XVSUBWEV_W_HU, 0x74308000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsubwev_d_wu", Opcode.XVSUBWEV_D_WU, 0x74310000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsubwev_q_du", Opcode.XVSUBWEV_Q_DU, 0x74318000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsubwod_h_bu", Opcode.XVSUBWOD_H_BU, 0x74340000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsubwod_w_hu", Opcode.XVSUBWOD_W_HU, 0x74348000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsubwod_d_wu", Opcode.XVSUBWOD_D_WU, 0x74350000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsubwod_q_du", Opcode.XVSUBWOD_Q_DU, 0x74358000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvaddwev_h_bu_b", Opcode.XVADDWEV_H_BU_B, 0x743E0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvaddwev_w_hu_h", Opcode.XVADDWEV_W_HU_H, 0x743E8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvaddwev_d_wu_w", Opcode.XVADDWEV_D_WU_W, 0x743F0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvaddwev_q_du_d", Opcode.XVADDWEV_Q_DU_D, 0x743F8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvaddwod_h_bu_b", Opcode.XVADDWOD_H_BU_B, 0x74400000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvaddwod_w_hu_h", Opcode.XVADDWOD_W_HU_H, 0x74408000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvaddwod_d_wu_w", Opcode.XVADDWOD_D_WU_W, 0x74410000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvaddwod_q_du_d", Opcode.XVADDWOD_Q_DU_D, 0x74418000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvavg_b", Opcode.XVAVG_B, 0x74640000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvavg_h", Opcode.XVAVG_H, 0x74648000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvavg_w", Opcode.XVAVG_W, 0x74650000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvavg_d", Opcode.XVAVG_D, 0x74658000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvavg_bu", Opcode.XVAVG_BU, 0x74660000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvavg_hu", Opcode.XVAVG_HU, 0x74668000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvavg_wu", Opcode.XVAVG_WU, 0x74670000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvavg_du", Opcode.XVAVG_DU, 0x74678000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvavgr_b", Opcode.XVAVGR_B, 0x74680000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvavgr_h", Opcode.XVAVGR_H, 0x74688000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvavgr_w", Opcode.XVAVGR_W, 0x74690000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvavgr_d", Opcode.XVAVGR_D, 0x74698000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvavgr_bu", Opcode.XVAVGR_BU, 0x746A0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvavgr_hu", Opcode.XVAVGR_HU, 0x746A8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvavgr_wu", Opcode.XVAVGR_WU, 0x746B0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvavgr_du", Opcode.XVAVGR_DU, 0x746B8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvabsd_b", Opcode.XVABSD_B, 0x74600000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvabsd_h", Opcode.XVABSD_H, 0x74608000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvabsd_w", Opcode.XVABSD_W, 0x74610000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvabsd_d", Opcode.XVABSD_D, 0x74618000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvabsd_bu", Opcode.XVABSD_BU, 0x74620000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvabsd_hu", Opcode.XVABSD_HU, 0x74628000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvabsd_wu", Opcode.XVABSD_WU, 0x74630000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvabsd_du", Opcode.XVABSD_DU, 0x74638000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvadda_b", Opcode.XVADDA_B, 0x745C0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvadda_h", Opcode.XVADDA_H, 0x745C8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvadda_w", Opcode.XVADDA_W, 0x745D0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvadda_d", Opcode.XVADDA_D, 0x745D8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmax_b", Opcode.XVMAX_B, 0x74700000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmax_h", Opcode.XVMAX_H, 0x74708000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmax_w", Opcode.XVMAX_W, 0x74710000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmax_d", Opcode.XVMAX_D, 0x74718000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmax_bu", Opcode.XVMAX_BU, 0x74740000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmax_hu", Opcode.XVMAX_HU, 0x74748000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmax_wu", Opcode.XVMAX_WU, 0x74750000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmax_du", Opcode.XVMAX_DU, 0x74758000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmin_b", Opcode.XVMIN_B, 0x74720000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmin_h", Opcode.XVMIN_H, 0x74728000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmin_w", Opcode.XVMIN_W, 0x74730000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmin_d", Opcode.XVMIN_D, 0x74738000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmin_bu", Opcode.XVMIN_BU, 0x74760000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmin_hu", Opcode.XVMIN_HU, 0x74768000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmin_wu", Opcode.XVMIN_WU, 0x74770000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmin_du", Opcode.XVMIN_DU, 0x74778000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmul_b", Opcode.XVMUL_B, 0x74840000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmul_h", Opcode.XVMUL_H, 0x74848000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmul_w", Opcode.XVMUL_W, 0x74850000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmul_d", Opcode.XVMUL_D, 0x74858000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmuh_b", Opcode.XVMUH_B, 0x74860000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmuh_h", Opcode.XVMUH_H, 0x74868000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmuh_w", Opcode.XVMUH_W, 0x74870000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmuh_d", Opcode.XVMUH_D, 0x74878000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmuh_bu", Opcode.XVMUH_BU, 0x74880000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmuh_hu", Opcode.XVMUH_HU, 0x74888000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmuh_wu", Opcode.XVMUH_WU, 0x74890000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmuh_du", Opcode.XVMUH_DU, 0x74898000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmulwev_h_b", Opcode.XVMULWEV_H_B, 0x74900000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmulwev_w_h", Opcode.XVMULWEV_W_H, 0x74908000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmulwev_d_w", Opcode.XVMULWEV_D_W, 0x74910000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmulwev_q_d", Opcode.XVMULWEV_Q_D, 0x74918000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmulwod_h_b", Opcode.XVMULWOD_H_B, 0x74920000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmulwod_w_h", Opcode.XVMULWOD_W_H, 0x74928000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmulwod_d_w", Opcode.XVMULWOD_D_W, 0x74930000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmulwod_q_d", Opcode.XVMULWOD_Q_D, 0x74938000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmulwev_h_bu", Opcode.XVMULWEV_H_BU, 0x74980000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmulwev_w_hu", Opcode.XVMULWEV_W_HU, 0x74988000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmulwev_d_wu", Opcode.XVMULWEV_D_WU, 0x74990000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmulwev_q_du", Opcode.XVMULWEV_Q_DU, 0x74998000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmulwod_h_bu", Opcode.XVMULWOD_H_BU, 0x749A0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmulwod_w_hu", Opcode.XVMULWOD_W_HU, 0x749A8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmulwod_d_wu", Opcode.XVMULWOD_D_WU, 0x749B0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmulwod_q_du", Opcode.XVMULWOD_Q_DU, 0x749B8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmulwev_h_bu_b", Opcode.XVMULWEV_H_BU_B, 0x74A00000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmulwev_w_hu_h", Opcode.XVMULWEV_W_HU_H, 0x74A08000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmulwev_d_wu_w", Opcode.XVMULWEV_D_WU_W, 0x74A10000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmulwev_q_du_d", Opcode.XVMULWEV_Q_DU_D, 0x74A18000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmulwod_h_bu_b", Opcode.XVMULWOD_H_BU_B, 0x74A20000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmulwod_w_hu_h", Opcode.XVMULWOD_W_HU_H, 0x74A28000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmulwod_d_wu_w", Opcode.XVMULWOD_D_WU_W, 0x74A30000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmulwod_q_du_d", Opcode.XVMULWOD_Q_DU_D, 0x74A38000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmadd_b", Opcode.XVMADD_B, 0x74A80000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmadd_h", Opcode.XVMADD_H, 0x74A88000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmadd_w", Opcode.XVMADD_W, 0x74A90000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmadd_d", Opcode.XVMADD_D, 0x74A98000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmsub_b", Opcode.XVMSUB_B, 0x74AA0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmsub_h", Opcode.XVMSUB_H, 0x74AA8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmsub_w", Opcode.XVMSUB_W, 0x74AB0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmsub_d", Opcode.XVMSUB_D, 0x74AB8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmaddwev_h_b", Opcode.XVMADDWEV_H_B, 0x74AC0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmaddwev_w_h", Opcode.XVMADDWEV_W_H, 0x74AC8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmaddwev_d_w", Opcode.XVMADDWEV_D_W, 0x74AD0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmaddwev_q_d", Opcode.XVMADDWEV_Q_D, 0x74AD8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmaddwod_h_b", Opcode.XVMADDWOD_H_B, 0x74AE0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmaddwod_w_h", Opcode.XVMADDWOD_W_H, 0x74AE8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmaddwod_d_w", Opcode.XVMADDWOD_D_W, 0x74AF0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmaddwod_q_d", Opcode.XVMADDWOD_Q_D, 0x74AF8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmaddwev_h_bu", Opcode.XVMADDWEV_H_BU, 0x74B40000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmaddwev_w_hu", Opcode.XVMADDWEV_W_HU, 0x74B48000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmaddwev_d_wu", Opcode.XVMADDWEV_D_WU, 0x74B50000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmaddwev_q_du", Opcode.XVMADDWEV_Q_DU, 0x74B58000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmaddwod_h_bu", Opcode.XVMADDWOD_H_BU, 0x74B60000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmaddwod_w_hu", Opcode.XVMADDWOD_W_HU, 0x74B68000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmaddwod_d_wu", Opcode.XVMADDWOD_D_WU, 0x74B70000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmaddwod_q_du", Opcode.XVMADDWOD_Q_DU, 0x74B78000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmaddwev_h_bu_b", Opcode.XVMADDWEV_H_BU_B, 0x74BC0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmaddwev_w_hu_h", Opcode.XVMADDWEV_W_HU_H, 0x74BC8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmaddwev_d_wu_w", Opcode.XVMADDWEV_D_WU_W, 0x74BD0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmaddwev_q_du_d", Opcode.XVMADDWEV_Q_DU_D, 0x74BD8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmaddwod_h_bu_b", Opcode.XVMADDWOD_H_BU_B, 0x74BE0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmaddwod_w_hu_h", Opcode.XVMADDWOD_W_HU_H, 0x74BE8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmaddwod_d_wu_w", Opcode.XVMADDWOD_D_WU_W, 0x74BF0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmaddwod_q_du_d", Opcode.XVMADDWOD_Q_DU_D, 0x74BF8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvdiv_b", Opcode.XVDIV_B, 0x74E00000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvdiv_h", Opcode.XVDIV_H, 0x74E08000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvdiv_w", Opcode.XVDIV_W, 0x74E10000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvdiv_d", Opcode.XVDIV_D, 0x74E18000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmod_b", Opcode.XVMOD_B, 0x74E20000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmod_h", Opcode.XVMOD_H, 0x74E28000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmod_w", Opcode.XVMOD_W, 0x74E30000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmod_d", Opcode.XVMOD_D, 0x74E38000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvdiv_bu", Opcode.XVDIV_BU, 0x74E40000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvdiv_hu", Opcode.XVDIV_HU, 0x74E48000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvdiv_wu", Opcode.XVDIV_WU, 0x74E50000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvdiv_du", Opcode.XVDIV_DU, 0x74E58000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmod_bu", Opcode.XVMOD_BU, 0x74E60000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmod_hu", Opcode.XVMOD_HU, 0x74E68000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmod_wu", Opcode.XVMOD_WU, 0x74E70000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvmod_du", Opcode.XVMOD_DU, 0x74E78000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsigncov_b", Opcode.XVSIGNCOV_B, 0x752E0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsigncov_h", Opcode.XVSIGNCOV_H, 0x752E8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsigncov_w", Opcode.XVSIGNCOV_W, 0x752F0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsigncov_d", Opcode.XVSIGNCOV_D, 0x752F8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvand_v", Opcode.XVAND_V, 0x75260000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvor_v", Opcode.XVOR_V, 0x75268000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvxor_v", Opcode.XVXOR_V, 0x75270000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvnor_v", Opcode.XVNOR_V, 0x75278000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvandn_v", Opcode.XVANDN_V, 0x75280000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvorn_v", Opcode.XVORN_V, 0x75288000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsll_b", Opcode.XVSLL_B, 0x74E80000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsll_h", Opcode.XVSLL_H, 0x74E88000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsll_w", Opcode.XVSLL_W, 0x74E90000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsll_d", Opcode.XVSLL_D, 0x74E98000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsrl_b", Opcode.XVSRL_B, 0x74EA0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsrl_h", Opcode.XVSRL_H, 0x74EA8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsrl_w", Opcode.XVSRL_W, 0x74EB0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsrl_d", Opcode.XVSRL_D, 0x74EB8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsra_b", Opcode.XVSRA_B, 0x74EC0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsra_h", Opcode.XVSRA_H, 0x74EC8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsra_w", Opcode.XVSRA_W, 0x74ED0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsra_d", Opcode.XVSRA_D, 0x74ED8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvrotr_b", Opcode.XVROTR_B, 0x74EE0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvrotr_h", Opcode.XVROTR_H, 0x74EE8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvrotr_w", Opcode.XVROTR_W, 0x74EF0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvrotr_d", Opcode.XVROTR_D, 0x74EF8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsrlr_b", Opcode.XVSRLR_B, 0x74F00000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsrlr_h", Opcode.XVSRLR_H, 0x74F08000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsrlr_w", Opcode.XVSRLR_W, 0x74F10000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsrlr_d", Opcode.XVSRLR_D, 0x74F18000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsrar_b", Opcode.XVSRAR_B, 0x74F20000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsrar_h", Opcode.XVSRAR_H, 0x74F28000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsrar_w", Opcode.XVSRAR_W, 0x74F30000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsrar_d", Opcode.XVSRAR_D, 0x74F38000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsrln_b_h", Opcode.XVSRLN_B_H, 0x74F48000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsrln_h_w", Opcode.XVSRLN_H_W, 0x74F50000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsrln_w_d", Opcode.XVSRLN_W_D, 0x74F58000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsran_b_h", Opcode.XVSRAN_B_H, 0x74F68000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsran_h_w", Opcode.XVSRAN_H_W, 0x74F70000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsran_w_d", Opcode.XVSRAN_W_D, 0x74F78000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsrlrn_b_h", Opcode.XVSRLRN_B_H, 0x74F88000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsrlrn_h_w", Opcode.XVSRLRN_H_W, 0x74F90000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsrlrn_w_d", Opcode.XVSRLRN_W_D, 0x74F98000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsrarn_b_h", Opcode.XVSRARN_B_H, 0x74FA8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsrarn_h_w", Opcode.XVSRARN_H_W, 0x74FB0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsrarn_w_d", Opcode.XVSRARN_W_D, 0x74FB8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvssrln_b_h", Opcode.XVSSRLN_B_H, 0x74FC8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvssrln_h_w", Opcode.XVSSRLN_H_W, 0x74FD0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvssrln_w_d", Opcode.XVSSRLN_W_D, 0x74FD8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvssran_b_h", Opcode.XVSSRAN_B_H, 0x74FE8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvssran_h_w", Opcode.XVSSRAN_H_W, 0x74FF0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvssran_w_d", Opcode.XVSSRAN_W_D, 0x74FF8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvssrln_bu_h", Opcode.XVSSRLN_BU_H, 0x75048000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvssrln_hu_w", Opcode.XVSSRLN_HU_W, 0x75050000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvssrln_wu_d", Opcode.XVSSRLN_WU_D, 0x75058000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvssran_bu_h", Opcode.XVSSRAN_BU_H, 0x75068000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvssran_hu_w", Opcode.XVSSRAN_HU_W, 0x75070000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvssran_wu_d", Opcode.XVSSRAN_WU_D, 0x75078000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvssrlrn_b_h", Opcode.XVSSRLRN_B_H, 0x75008000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvssrlrn_h_w", Opcode.XVSSRLRN_H_W, 0x75010000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvssrlrn_w_d", Opcode.XVSSRLRN_W_D, 0x75018000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvssrarn_b_h", Opcode.XVSSRARN_B_H, 0x75028000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvssrarn_h_w", Opcode.XVSSRARN_H_W, 0x75030000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvssrarn_w_d", Opcode.XVSSRARN_W_D, 0x75038000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvssrlrn_bu_h", Opcode.XVSSRLRN_BU_H, 0x75088000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvssrlrn_hu_w", Opcode.XVSSRLRN_HU_W, 0x75090000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvssrlrn_wu_d", Opcode.XVSSRLRN_WU_D, 0x75098000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvssrarn_bu_h", Opcode.XVSSRARN_BU_H, 0x750A8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvssrarn_hu_w", Opcode.XVSSRARN_HU_W, 0x750B0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvssrarn_wu_d", Opcode.XVSSRARN_WU_D, 0x750B8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvbitclr_b", Opcode.XVBITCLR_B, 0x750C0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvbitclr_h", Opcode.XVBITCLR_H, 0x750C8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvbitclr_w", Opcode.XVBITCLR_W, 0x750D0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvbitclr_d", Opcode.XVBITCLR_D, 0x750D8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvbitset_b", Opcode.XVBITSET_B, 0x750E0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvbitset_h", Opcode.XVBITSET_H, 0x750E8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvbitset_w", Opcode.XVBITSET_W, 0x750F0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvbitset_d", Opcode.XVBITSET_D, 0x750F8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvbitrev_b", Opcode.XVBITREV_B, 0x75100000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvbitrev_h", Opcode.XVBITREV_H, 0x75108000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvbitrev_w", Opcode.XVBITREV_W, 0x75110000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvbitrev_d", Opcode.XVBITREV_D, 0x75118000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvfrstp_b", Opcode.XVFRSTP_B, 0x752B0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvfrstp_h", Opcode.XVFRSTP_H, 0x752B8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvfadd_s", Opcode.XVFADD_S, 0x75308000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvfadd_d", Opcode.XVFADD_D, 0x75310000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvfsub_s", Opcode.XVFSUB_S, 0x75328000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvfsub_d", Opcode.XVFSUB_D, 0x75330000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvfmul_s", Opcode.XVFMUL_S, 0x75388000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvfmul_d", Opcode.XVFMUL_D, 0x75390000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvfdiv_s", Opcode.XVFDIV_S, 0x753A8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvfdiv_d", Opcode.XVFDIV_D, 0x753B0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvfmax_s", Opcode.XVFMAX_S, 0x753C8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvfmax_d", Opcode.XVFMAX_D, 0x753D0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvfmin_s", Opcode.XVFMIN_S, 0x753E8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvfmin_d", Opcode.XVFMIN_D, 0x753F0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvfmaxa_s", Opcode.XVFMAXA_S, 0x75408000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvfmaxa_d", Opcode.XVFMAXA_D, 0x75410000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvfmina_s", Opcode.XVFMINA_S, 0x75428000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvfmina_d", Opcode.XVFMINA_D, 0x75430000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvfcvt_h_s", Opcode.XVFCVT_H_S, 0x75460000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvfcvt_s_d", Opcode.XVFCVT_S_D, 0x75468000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvftintrne_w_d", Opcode.XVFTINTRNE_W_D, 0x754B8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvftintrz_w_d", Opcode.XVFTINTRZ_W_D, 0x754B0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvftintrp_w_d", Opcode.XVFTINTRP_W_D, 0x754A8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvftintrm_w_d", Opcode.XVFTINTRM_W_D, 0x754A0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvftint_w_d", Opcode.XVFTINT_W_D, 0x75498000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvffint_s_l", Opcode.XVFFINT_S_L, 0x75480000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvseq_b", Opcode.XVSEQ_B, 0x74000000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvseq_h", Opcode.XVSEQ_H, 0x74008000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvseq_w", Opcode.XVSEQ_W, 0x74010000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvseq_d", Opcode.XVSEQ_D, 0x74018000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsle_b", Opcode.XVSLE_B, 0x74020000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsle_h", Opcode.XVSLE_H, 0x74028000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsle_w", Opcode.XVSLE_W, 0x74030000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsle_d", Opcode.XVSLE_D, 0x74038000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsle_bu", Opcode.XVSLE_BU, 0x74040000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsle_hu", Opcode.XVSLE_HU, 0x74048000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsle_wu", Opcode.XVSLE_WU, 0x74050000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvsle_du", Opcode.XVSLE_DU, 0x74058000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvslt_b", Opcode.XVSLT_B, 0x74060000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvslt_h", Opcode.XVSLT_H, 0x74068000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvslt_w", Opcode.XVSLT_W, 0x74070000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvslt_d", Opcode.XVSLT_D, 0x74078000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvslt_bu", Opcode.XVSLT_BU, 0x74080000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvslt_hu", Opcode.XVSLT_HU, 0x74088000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvslt_wu", Opcode.XVSLT_WU, 0x74090000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvslt_du", Opcode.XVSLT_DU, 0x74098000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvpackev_b", Opcode.XVPACKEV_B, 0x75160000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvpackev_h", Opcode.XVPACKEV_H, 0x75168000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvpackev_w", Opcode.XVPACKEV_W, 0x75170000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvpackev_d", Opcode.XVPACKEV_D, 0x75178000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvpackod_b", Opcode.XVPACKOD_B, 0x75180000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvpackod_h", Opcode.XVPACKOD_H, 0x75188000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvpackod_w", Opcode.XVPACKOD_W, 0x75190000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvpackod_d", Opcode.XVPACKOD_D, 0x75198000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvpickev_b", Opcode.XVPICKEV_B, 0x751E0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvpickev_h", Opcode.XVPICKEV_H, 0x751E8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvpickev_w", Opcode.XVPICKEV_W, 0x751F0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvpickev_d", Opcode.XVPICKEV_D, 0x751F8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvpickod_b", Opcode.XVPICKOD_B, 0x75200000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvpickod_h", Opcode.XVPICKOD_H, 0x75208000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvpickod_w", Opcode.XVPICKOD_W, 0x75210000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvpickod_d", Opcode.XVPICKOD_D, 0x75218000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvilvl_b", Opcode.XVILVL_B, 0x751A0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvilvl_h", Opcode.XVILVL_H, 0x751A8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvilvl_w", Opcode.XVILVL_W, 0x751B0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvilvl_d", Opcode.XVILVL_D, 0x751B8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvilvh_b", Opcode.XVILVH_B, 0x751C0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvilvh_h", Opcode.XVILVH_H, 0x751C8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvilvh_w", Opcode.XVILVH_W, 0x751D0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvilvh_d", Opcode.XVILVH_D, 0x751D8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvshuf_h", Opcode.XVSHUF_H, 0x757A8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvshuf_w", Opcode.XVSHUF_W, 0x757B0000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvshuf_d", Opcode.XVSHUF_D, 0x757B8000, 0xFFFF8000, EncodingFormat.VVV)
        self._add_instruction("xvperm_w", Opcode.XVPERM_W, 0x757D0000, 0xFFFF8000, EncodingFormat.VVV)

        # VVV_FCOND format instructions
        self._add_instruction("vfcmp_cond_s", Opcode.VFCMP_COND_S, 0x0C500000, 0xFFF00000, EncodingFormat.VVV_FCOND)
        self._add_instruction("vfcmp_cond_d", Opcode.VFCMP_COND_D, 0x0C600000, 0xFFF00000, EncodingFormat.VVV_FCOND)
        self._add_instruction("xvfcmp_cond_s", Opcode.XVFCMP_COND_S, 0x0C900000, 0xFFF00000, EncodingFormat.VVV_FCOND)
        self._add_instruction("xvfcmp_cond_d", Opcode.XVFCMP_COND_D, 0x0CA00000, 0xFFF00000, EncodingFormat.VVV_FCOND)

        # VVVV format instructions
        self._add_instruction("vfmadd_s", Opcode.VFMADD_S, 0x09100000, 0xFFF00000, EncodingFormat.VVVV)
        self._add_instruction("vfmadd_d", Opcode.VFMADD_D, 0x09200000, 0xFFF00000, EncodingFormat.VVVV)
        self._add_instruction("vfmsub_s", Opcode.VFMSUB_S, 0x09500000, 0xFFF00000, EncodingFormat.VVVV)
        self._add_instruction("vfmsub_d", Opcode.VFMSUB_D, 0x09600000, 0xFFF00000, EncodingFormat.VVVV)
        self._add_instruction("vfnmadd_s", Opcode.VFNMADD_S, 0x09900000, 0xFFF00000, EncodingFormat.VVVV)
        self._add_instruction("vfnmadd_d", Opcode.VFNMADD_D, 0x09A00000, 0xFFF00000, EncodingFormat.VVVV)
        self._add_instruction("vfnmsub_s", Opcode.VFNMSUB_S, 0x09D00000, 0xFFF00000, EncodingFormat.VVVV)
        self._add_instruction("vfnmsub_d", Opcode.VFNMSUB_D, 0x09E00000, 0xFFF00000, EncodingFormat.VVVV)
        self._add_instruction("vbitsel_v", Opcode.VBITSEL_V, 0x0D100000, 0xFFF00000, EncodingFormat.VVVV)
        self._add_instruction("vshuf_b", Opcode.VSHUF_B, 0x0D500000, 0xFFF00000, EncodingFormat.VVVV)
        self._add_instruction("xvfmadd_s", Opcode.XVFMADD_S, 0x0A100000, 0xFFF00000, EncodingFormat.VVVV)
        self._add_instruction("xvfmadd_d", Opcode.XVFMADD_D, 0x0A200000, 0xFFF00000, EncodingFormat.VVVV)
        self._add_instruction("xvfmsub_s", Opcode.XVFMSUB_S, 0x0A500000, 0xFFF00000, EncodingFormat.VVVV)
        self._add_instruction("xvfmsub_d", Opcode.XVFMSUB_D, 0x0A600000, 0xFFF00000, EncodingFormat.VVVV)
        self._add_instruction("xvfnmadd_s", Opcode.XVFNMADD_S, 0x0A900000, 0xFFF00000, EncodingFormat.VVVV)
        self._add_instruction("xvfnmadd_d", Opcode.XVFNMADD_D, 0x0AA00000, 0xFFF00000, EncodingFormat.VVVV)
        self._add_instruction("xvfnmsub_s", Opcode.XVFNMSUB_S, 0x0AD00000, 0xFFF00000, EncodingFormat.VVVV)
        self._add_instruction("xvfnmsub_d", Opcode.XVFNMSUB_D, 0x0AE00000, 0xFFF00000, EncodingFormat.VVVV)
        self._add_instruction("xvbitsel_v", Opcode.XVBITSEL_V, 0x0D200000, 0xFFF00000, EncodingFormat.VVVV)
        self._add_instruction("xvshuf_b", Opcode.XVSHUF_B, 0x0D600000, 0xFFF00000, EncodingFormat.VVVV)

    def _add_instruction(self, name: str, opcode_enum: Opcode, opcode: int, mask: int, format: EncodingFormat):
        self.instruction_defs.append(InstructionDef(name, opcode_enum, opcode, mask, format))

    def decode_operands(self, encoded: int, format: EncodingFormat) -> List:
        if format == EncodingFormat.I15:
            # Format: i15
            return [("imm", self._extract_field(encoded, 0, 15))]

        if format == EncodingFormat.RR:
            # Format: rr
            return [("rd", self._extract_field(encoded, 0, 5)), ("rj", self._extract_field(encoded, 5, 5))]

        if format == EncodingFormat.RR_JK:
            # Format: rr_jk
            return [("rj", self._extract_field(encoded, 5, 5)), ("rk", self._extract_field(encoded, 10, 5))]

        if format == EncodingFormat.RRR:
            # Format: rrr
            return [("rd", self._extract_field(encoded, 0, 5)), ("rj", self._extract_field(encoded, 5, 5)), ("rk", self._extract_field(encoded, 10, 5))]

        if format == EncodingFormat.R_I20:
            # Format: r_i20
            return [("rd", self._extract_field(encoded, 0, 5)), ("imm", self._extract_field(encoded, 5, 20))]

        if format == EncodingFormat.RR_UI5:
            # Format: rr_ui5
            return [("rd", self._extract_field(encoded, 0, 5)), ("rj", self._extract_field(encoded, 5, 5)), ("imm", self._extract_field(encoded, 10, 5))]

        if format == EncodingFormat.RR_UI6:
            # Format: rr_ui6
            return [("rd", self._extract_field(encoded, 0, 5)), ("rj", self._extract_field(encoded, 5, 5)), ("imm", self._extract_field(encoded, 10, 6))]

        if format == EncodingFormat.RR_UI8:
            # Format: rr_ui8
            return [("rd", self._extract_field(encoded, 0, 5)), ("rj", self._extract_field(encoded, 5, 5)), ("imm", self._extract_field(encoded, 10, 8))]

        if format == EncodingFormat.RR_I12:
            # Format: rr_i12
            return [("rd", self._extract_field(encoded, 0, 5)), ("rj", self._extract_field(encoded, 5, 5)), ("imm", self._extract_field(encoded, 10, 12))]

        if format == EncodingFormat.RR_UI12:
            # Format: rr_ui12
            return [("rd", self._extract_field(encoded, 0, 5)), ("rj", self._extract_field(encoded, 5, 5)), ("imm", self._extract_field(encoded, 10, 12))]

        if format == EncodingFormat.RR_I14S2:
            # Format: rr_i14s2
            return [("rd", self._extract_field(encoded, 0, 5)), ("rj", self._extract_field(encoded, 5, 5)), ("imm", self._extract_field(encoded, 10, 14))]

        if format == EncodingFormat.RR_I16:
            # Format: rr_i16
            return [("rd", self._extract_field(encoded, 0, 5)), ("rj", self._extract_field(encoded, 5, 5)), ("imm", self._extract_field(encoded, 10, 16))]

        if format == EncodingFormat.RR_I16S2:
            # Format: rr_i16s2
            return [("rd", self._extract_field(encoded, 0, 5)), ("rj", self._extract_field(encoded, 5, 5)), ("offs", self._extract_field(encoded, 10, 16), 16)]

        if format == EncodingFormat.HINT_R_I12:
            # Format: hint_r_i12
            return [("hint", self._extract_field(encoded, 0, 5)), ("rj", self._extract_field(encoded, 5, 5)), ("imm", self._extract_field(encoded, 10, 12))]

        if format == EncodingFormat.HINT_RR:
            # Format: hint_rr
            return [("hint", self._extract_field(encoded, 0, 5)), ("rj", self._extract_field(encoded, 5, 5)), ("rk", self._extract_field(encoded, 10, 5))]

        if format == EncodingFormat.RRR_SA2P1:
            # Format: rrr_sa2p1
            sa_value = self._extract_field(encoded, 15, 2) + 1  # sa2p1 transform
            return [("rd", self._extract_field(encoded, 0, 5)), ("rj", self._extract_field(encoded, 5, 5)), ("rk", self._extract_field(encoded, 10, 5)), ("sa", sa_value)]

        if format == EncodingFormat.RRR_SA2:
            # Format: rrr_sa2
            return [("rd", self._extract_field(encoded, 0, 5)), ("rj", self._extract_field(encoded, 5, 5)), ("rk", self._extract_field(encoded, 10, 5)), ("sa", self._extract_field(encoded, 15, 2))]

        if format == EncodingFormat.RRR_SA3:
            # Format: rrr_sa3
            return [("rd", self._extract_field(encoded, 0, 5)), ("rj", self._extract_field(encoded, 5, 5)), ("rk", self._extract_field(encoded, 10, 5)), ("sa", self._extract_field(encoded, 15, 3))]

        if format == EncodingFormat.RR_2BW:
            # Format: rr_2bw
            return [("rd", self._extract_field(encoded, 0, 5)), ("rj", self._extract_field(encoded, 5, 5)), ("ls", self._extract_field(encoded, 10, 5)), ("ms", self._extract_field(encoded, 16, 5))]

        if format == EncodingFormat.RR_2BD:
            # Format: rr_2bd
            return [("rd", self._extract_field(encoded, 0, 5)), ("rj", self._extract_field(encoded, 5, 5)), ("ls", self._extract_field(encoded, 10, 6)), ("ms", self._extract_field(encoded, 16, 6))]

        if format == EncodingFormat.FF:
            # Format: ff
            return [("fd", self._extract_field(encoded, 0, 5)), ("fj", self._extract_field(encoded, 5, 5))]

        if format == EncodingFormat.FFF:
            # Format: fff
            return [("fd", self._extract_field(encoded, 0, 5)), ("fj", self._extract_field(encoded, 5, 5)), ("fk", self._extract_field(encoded, 10, 5))]

        if format == EncodingFormat.FFFF:
            # Format: ffff
            return [("fd", self._extract_field(encoded, 0, 5)), ("fj", self._extract_field(encoded, 5, 5)), ("fk", self._extract_field(encoded, 10, 5)), ("fa", self._extract_field(encoded, 15, 5))]

        if format == EncodingFormat.CFF_FCOND:
            # Format: cff_fcond
            return [("cd", self._extract_field(encoded, 0, 3)), ("fj", self._extract_field(encoded, 5, 5)), ("fk", self._extract_field(encoded, 10, 5)), ("fcond", self._extract_field(encoded, 15, 5))]

        if format == EncodingFormat.FFFC:
            # Format: fffc
            return [("fd", self._extract_field(encoded, 0, 5)), ("fj", self._extract_field(encoded, 5, 5)), ("fk", self._extract_field(encoded, 10, 5)), ("ca", self._extract_field(encoded, 15, 3))]

        if format == EncodingFormat.FR:
            # Format: fr
            return [("fd", self._extract_field(encoded, 0, 5)), ("rj", self._extract_field(encoded, 5, 5))]

        if format == EncodingFormat.RF:
            # Format: rf
            return [("rd", self._extract_field(encoded, 0, 5)), ("fj", self._extract_field(encoded, 5, 5))]

        if format == EncodingFormat.FCSRD_R:
            # Format: fcsrd_r
            return [("fcsrd", self._extract_field(encoded, 0, 5)), ("rj", self._extract_field(encoded, 5, 5))]

        if format == EncodingFormat.R_FCSRS:
            # Format: r_fcsrs
            return [("rd", self._extract_field(encoded, 0, 5)), ("fcsrs", self._extract_field(encoded, 5, 5))]

        if format == EncodingFormat.CF:
            # Format: cf
            return [("cd", self._extract_field(encoded, 0, 3)), ("fj", self._extract_field(encoded, 5, 5))]

        if format == EncodingFormat.FC:
            # Format: fc
            return [("fd", self._extract_field(encoded, 0, 5)), ("cj", self._extract_field(encoded, 5, 3))]

        if format == EncodingFormat.CR:
            # Format: cr
            return [("cd", self._extract_field(encoded, 0, 3)), ("rj", self._extract_field(encoded, 5, 5))]

        if format == EncodingFormat.RC:
            # Format: rc
            return [("rd", self._extract_field(encoded, 0, 5)), ("cj", self._extract_field(encoded, 5, 3))]

        if format == EncodingFormat.FRR:
            # Format: frr
            return [("fd", self._extract_field(encoded, 0, 5)), ("rj", self._extract_field(encoded, 5, 5)), ("rk", self._extract_field(encoded, 10, 5))]

        if format == EncodingFormat.FR_I12:
            # Format: fr_i12
            return [("fd", self._extract_field(encoded, 0, 5)), ("rj", self._extract_field(encoded, 5, 5)), ("imm", self._sign_extend(self._extract_field(encoded, 10, 12), 12))]

        if format == EncodingFormat.R_OFFS21:
            # Format: r_offs21
            # Combine offs_l and offs_h to offs
            return [("rj", self._extract_field(encoded, 5, 5)), ("offs", ((self._extract_field(encoded, 0, 5) << 16) | self._extract_field(encoded, 10, 16)), 21)]
        

        if format == EncodingFormat.C_OFFS21:
            # Format: c_offs21
            # Combine offs_l and offs_h to offs
            return [("cj", self._extract_field(encoded, 5, 3)), ("offs", ((self._extract_field(encoded, 0, 5) << 16) | self._extract_field(encoded, 10, 16)), 21)]

        if format == EncodingFormat.OFFS26:
            # Format: offs26
            # Combine offs_l and offs_h to offs
            return [("offs", ((self._extract_field(encoded, 0, 10) << 16) | self._extract_field(encoded, 10, 16)), 26)]

        if format == EncodingFormat.RR_OFFS16:
            # Format: rr_offs16
            return [("rd", self._extract_field(encoded, 0, 5)), ("rj", self._extract_field(encoded, 5, 5)), ("offs", self._extract_field(encoded, 10, 16), 16)]

        if format == EncodingFormat.R_CSR:
            # Format: r_csr
            return [("rd", self._extract_field(encoded, 0, 5)), ("csr", self._extract_field(encoded, 10, 14))]

        if format == EncodingFormat.RR_CSR:
            # Format: rr_csr
            return [("rd", self._extract_field(encoded, 0, 5)), ("rj", self._extract_field(encoded, 5, 5)), ("csr", self._extract_field(encoded, 10, 14))]

        if format == EncodingFormat.EMPTY:
            # Format: empty
            return []

        if format == EncodingFormat.I_RR:
            # Format: i_rr
            return [("imm", self._extract_field(encoded, 0, 5)), ("rj", self._extract_field(encoded, 5, 5)), ("rk", self._extract_field(encoded, 10, 5))]

        if format == EncodingFormat.COP_R_I:
            # Format: cop_r_i
            return [("cop", self._extract_field(encoded, 0, 5)), ("rj", self._extract_field(encoded, 5, 5)), ("imm", self._sign_extend(self._extract_field(encoded, 10, 12), 12))]

        if format == EncodingFormat.J_I:
            # Format: j_i
            return [("rj", self._extract_field(encoded, 5, 5)), ("imm", self._extract_field(encoded, 10, 8))]

        if format == EncodingFormat.VV:
            # Format: vv
            return [("vd", self._extract_field(encoded, 0, 5)), ("vj", self._extract_field(encoded, 5, 5))]

        if format == EncodingFormat.CV:
            # Format: cv
            return [("cd", self._extract_field(encoded, 0, 3)), ("vj", self._extract_field(encoded, 5, 5))]

        if format == EncodingFormat.VVV:
            # Format: vvv
            return [("vd", self._extract_field(encoded, 0, 5)), ("vj", self._extract_field(encoded, 5, 5)), ("vk", self._extract_field(encoded, 10, 5))]

        if format == EncodingFormat.VV_UI1:
            # Format: vv_ui1
            return [("vd", self._extract_field(encoded, 0, 5)), ("vj", self._extract_field(encoded, 5, 5)), ("imm", self._extract_field(encoded, 10, 1))]

        if format == EncodingFormat.VV_UI2:
            # Format: vv_ui2
            return [("vd", self._extract_field(encoded, 0, 5)), ("vj", self._extract_field(encoded, 5, 5)), ("imm", self._extract_field(encoded, 10, 2))]

        if format == EncodingFormat.VV_UI3:
            # Format: vv_ui3
            return [("vd", self._extract_field(encoded, 0, 5)), ("vj", self._extract_field(encoded, 5, 5)), ("imm", self._extract_field(encoded, 10, 3))]

        if format == EncodingFormat.VV_UI4:
            # Format: vv_ui4
            return [("vd", self._extract_field(encoded, 0, 5)), ("vj", self._extract_field(encoded, 5, 5)), ("imm", self._extract_field(encoded, 10, 4))]

        if format == EncodingFormat.VV_UI5:
            # Format: vv_ui5
            return [("vd", self._extract_field(encoded, 0, 5)), ("vj", self._extract_field(encoded, 5, 5)), ("imm", self._extract_field(encoded, 10, 5))]

        if format == EncodingFormat.VV_UI6:
            # Format: vv_ui6
            return [("vd", self._extract_field(encoded, 0, 5)), ("vj", self._extract_field(encoded, 5, 5)), ("imm", self._extract_field(encoded, 10, 6))]

        if format == EncodingFormat.VV_UI7:
            # Format: vv_ui7
            return [("vd", self._extract_field(encoded, 0, 5)), ("vj", self._extract_field(encoded, 5, 5)), ("imm", self._extract_field(encoded, 10, 7))]

        if format == EncodingFormat.VV_UI8:
            # Format: vv_ui8
            return [("vd", self._extract_field(encoded, 0, 5)), ("vj", self._extract_field(encoded, 5, 5)), ("imm", self._extract_field(encoded, 10, 8))]

        if format == EncodingFormat.VV_I5:
            # Format: vv_i5
            return [("vd", self._extract_field(encoded, 0, 5)), ("vj", self._extract_field(encoded, 5, 5)), ("imm", self._sign_extend(self._extract_field(encoded, 10, 5), 5))]

        if format == EncodingFormat.VVVV:
            # Format: vvvv
            return [("vd", self._extract_field(encoded, 0, 5)), ("vj", self._extract_field(encoded, 5, 5)), ("vk", self._extract_field(encoded, 10, 5)), ("va", self._extract_field(encoded, 15, 5))]

        if format == EncodingFormat.VVV_FCOND:
            # Format: vvv_fcond
            return [("vd", self._extract_field(encoded, 0, 5)), ("vj", self._extract_field(encoded, 5, 5)), ("vk", self._extract_field(encoded, 10, 5)), ("fcond", self._extract_field(encoded, 15, 5))]

        if format == EncodingFormat.VR_UI4:
            # Format: vr_ui4
            return [("vd", self._extract_field(encoded, 0, 5)), ("rj", self._extract_field(encoded, 5, 5)), ("imm", self._extract_field(encoded, 10, 4))]

        if format == EncodingFormat.VR_UI3:
            # Format: vr_ui3
            return [("vd", self._extract_field(encoded, 0, 5)), ("rj", self._extract_field(encoded, 5, 5)), ("imm", self._extract_field(encoded, 10, 3))]

        if format == EncodingFormat.VR_UI2:
            # Format: vr_ui2
            return [("vd", self._extract_field(encoded, 0, 5)), ("rj", self._extract_field(encoded, 5, 5)), ("imm", self._extract_field(encoded, 10, 2))]

        if format == EncodingFormat.VR_UI1:
            # Format: vr_ui1
            return [("vd", self._extract_field(encoded, 0, 5)), ("rj", self._extract_field(encoded, 5, 5)), ("imm", self._extract_field(encoded, 10, 1))]

        if format == EncodingFormat.RV_UI4:
            # Format: rv_ui4
            return [("rd", self._extract_field(encoded, 0, 5)), ("vj", self._extract_field(encoded, 5, 5)), ("imm", self._extract_field(encoded, 10, 4))]

        if format == EncodingFormat.RV_UI3:
            # Format: rv_ui3
            return [("rd", self._extract_field(encoded, 0, 5)), ("vj", self._extract_field(encoded, 5, 5)), ("imm", self._extract_field(encoded, 10, 3))]

        if format == EncodingFormat.RV_UI2:
            # Format: rv_ui2
            return [("rd", self._extract_field(encoded, 0, 5)), ("vj", self._extract_field(encoded, 5, 5)), ("imm", self._extract_field(encoded, 10, 2))]

        if format == EncodingFormat.RV_UI1:
            # Format: rv_ui1
            return [("rd", self._extract_field(encoded, 0, 5)), ("vj", self._extract_field(encoded, 5, 5)), ("imm", self._extract_field(encoded, 10, 1))]

        if format == EncodingFormat.VR:
            # Format: vr
            return [("vd", self._extract_field(encoded, 0, 5)), ("rj", self._extract_field(encoded, 5, 5))]

        if format == EncodingFormat.VVR:
            # Format: vvr
            return [("vd", self._extract_field(encoded, 0, 5)), ("vj", self._extract_field(encoded, 5, 5)), ("rk", self._extract_field(encoded, 10, 5))]

        if format == EncodingFormat.VR_I9:
            # Format: vr_i9
            return [("vd", self._extract_field(encoded, 0, 5)), ("rj", self._extract_field(encoded, 5, 5))]

        if format == EncodingFormat.VR_I10:
            # Format: vr_i10
            return [("vd", self._extract_field(encoded, 0, 5)), ("rj", self._extract_field(encoded, 5, 5))]

        if format == EncodingFormat.VR_I11:
            # Format: vr_i11
            return [("vd", self._extract_field(encoded, 0, 5)), ("rj", self._extract_field(encoded, 5, 5))]

        if format == EncodingFormat.VR_I12:
            # Format: vr_i12
            return [("vd", self._extract_field(encoded, 0, 5)), ("rj", self._extract_field(encoded, 5, 5)), ("imm", self._extract_field(encoded, 10, 12), 12)]

        if format == EncodingFormat.VR_I8I1:
            # Format: vr_i8i1
            return [("vd", self._extract_field(encoded, 0, 5)), ("rj", self._extract_field(encoded, 5, 5)), ("imm2", self._extract_field(encoded, 18, 1))]

        if format == EncodingFormat.VR_I8I2:
            # Format: vr_i8i2
            return [("vd", self._extract_field(encoded, 0, 5)), ("rj", self._extract_field(encoded, 5, 5)), ("imm2", self._extract_field(encoded, 18, 2))]

        if format == EncodingFormat.VR_I8I3:
            # Format: vr_i8i3
            return [("vd", self._extract_field(encoded, 0, 5)), ("rj", self._extract_field(encoded, 5, 5)), ("imm2", self._extract_field(encoded, 18, 3))]

        if format == EncodingFormat.VR_I8I4:
            # Format: vr_i8i4
            return [("vd", self._extract_field(encoded, 0, 5)), ("rj", self._extract_field(encoded, 5, 5)), ("imm", self._sign_extend(self._extract_field(encoded, 10, 8), 8)), ("imm2", self._extract_field(encoded, 18, 4))]

        if format == EncodingFormat.VR_I8I2X:
            # Format: vr_i8i2x
            return [("vd", self._extract_field(encoded, 0, 5)), ("rj", self._extract_field(encoded, 5, 5)), ("imm2", self._extract_field(encoded, 18, 2))]

        if format == EncodingFormat.VR_I8I3X:
            # Format: vr_i8i3x
            return [("vd", self._extract_field(encoded, 0, 5)), ("rj", self._extract_field(encoded, 5, 5)), ("imm2", self._extract_field(encoded, 18, 3))]

        if format == EncodingFormat.VR_I8I4X:
            # Format: vr_i8i4x
            return [("vd", self._extract_field(encoded, 0, 5)), ("rj", self._extract_field(encoded, 5, 5)), ("imm2", self._extract_field(encoded, 18, 4))]

        if format == EncodingFormat.VR_I8I5X:
            # Format: vr_i8i5x
            return [("vd", self._extract_field(encoded, 0, 5)), ("rj", self._extract_field(encoded, 5, 5)), ("imm", self._sign_extend(self._extract_field(encoded, 10, 8), 8)), ("imm2", self._extract_field(encoded, 18, 5))]

        if format == EncodingFormat.VRR:
            # Format: vrr
            return [("vd", self._extract_field(encoded, 0, 5)), ("rj", self._extract_field(encoded, 5, 5)), ("rk", self._extract_field(encoded, 10, 5))]

        if format == EncodingFormat.V_I13:
            # Format: v_i13
            return [("vd", self._extract_field(encoded, 0, 5)), ("imm", self._extract_field(encoded, 5, 13))]

        return []
 
    def format_instruction(self, inst: Instruction) -> str:
        result = f"{inst.instruction_def.name:<12}"

        if inst.instruction_def.format == EncodingFormat.I15:
            result += f"0x{inst.operands.imm:x}"

        if inst.instruction_def.format == EncodingFormat.RR:
            result += f"r{inst.operands.rd}" + f", r{inst.operands.rj}"

        if inst.instruction_def.format == EncodingFormat.RR_JK:
            result += f"r{inst.operands.rj}" + f", r{inst.operands.rk}"

        if inst.instruction_def.format == EncodingFormat.RRR:
            result += f"r{inst.operands.rd}" + f", r{inst.operands.rj}" + f", r{inst.operands.rk}"

        if inst.instruction_def.format == EncodingFormat.R_I20:
            result += f"r{inst.operands.rd}" + f", {inst.operands.imm}"

        if inst.instruction_def.format == EncodingFormat.RR_UI5:
            result += f"r{inst.operands.rd}" + f", r{inst.operands.rj}" + f", 0x{inst.operands.imm:x}"

        if inst.instruction_def.format == EncodingFormat.RR_UI6:
            result += f"r{inst.operands.rd}" + f", r{inst.operands.rj}" + f", 0x{inst.operands.imm:x}"

        if inst.instruction_def.format == EncodingFormat.RR_UI8:
            result += f"r{inst.operands.rd}" + f", r{inst.operands.rj}" + f", 0x{inst.operands.imm:x}"

        if inst.instruction_def.format == EncodingFormat.RR_I12:
            result += f"r{inst.operands.rd}" + f", r{inst.operands.rj}" + f", {inst.operands.imm}"

        if inst.instruction_def.format == EncodingFormat.RR_UI12:
            result += f"r{inst.operands.rd}" + f", r{inst.operands.rj}" + f", 0x{inst.operands.imm:x}"

        if inst.instruction_def.format == EncodingFormat.RR_I14S2:
            result += f"r{inst.operands.rd}" + f", r{inst.operands.rj}" + f", {inst.operands.imm}"

        if inst.instruction_def.format == EncodingFormat.RR_I16:
            result += f"r{inst.operands.rd}" + f", r{inst.operands.rj}" + f", {inst.operands.imm}"

        if inst.instruction_def.format == EncodingFormat.RR_I16S2:
            result += f"r{inst.operands.rd}" + f", r{inst.operands.rj}" + f", 0x{inst.operands.offs:x}"

        if inst.instruction_def.format == EncodingFormat.HINT_R_I12:
            result += f"{inst.operands.hint}" + f", r{inst.operands.rj}" + f", {inst.operands.imm}"

        if inst.instruction_def.format == EncodingFormat.HINT_RR:
            result += f"{inst.operands.hint}" + f", r{inst.operands.rj}" + f", r{inst.operands.rk}"

        if inst.instruction_def.format == EncodingFormat.RRR_SA2P1:
            result += f"r{inst.operands.rd}" + f", r{inst.operands.rj}" + f", r{inst.operands.rk}" + f", {inst.operands.sa}"

        if inst.instruction_def.format == EncodingFormat.RRR_SA2:
            result += f"r{inst.operands.rd}" + f", r{inst.operands.rj}" + f", r{inst.operands.rk}" + f", {inst.operands.sa}"

        if inst.instruction_def.format == EncodingFormat.RRR_SA3:
            result += f"r{inst.operands.rd}" + f", r{inst.operands.rj}" + f", r{inst.operands.rk}" + f", {inst.operands.sa}"

        if inst.instruction_def.format == EncodingFormat.RR_2BW:
            result += f"r{inst.operands.rd}" + f", r{inst.operands.rj}" + f", {inst.operands.ls}" + f", {inst.operands.ms}"

        if inst.instruction_def.format == EncodingFormat.RR_2BD:
            result += f"r{inst.operands.rd}" + f", r{inst.operands.rj}" + f", {inst.operands.ls}" + f", {inst.operands.ms}"

        if inst.instruction_def.format == EncodingFormat.FF:
            result += f"f{inst.operands.fd}" + f", f{inst.operands.fj}"

        if inst.instruction_def.format == EncodingFormat.FFF:
            result += f"f{inst.operands.fd}" + f", f{inst.operands.fj}" + f", f{inst.operands.fk}"

        if inst.instruction_def.format == EncodingFormat.FFFF:
            result += f"f{inst.operands.fd}" + f", f{inst.operands.fj}" + f", f{inst.operands.fk}" + f", f{inst.operands.fa}"

        if inst.instruction_def.format == EncodingFormat.CFF_FCOND:
            result += f"c{inst.operands.cd}" + f", f{inst.operands.fj}" + f", f{inst.operands.fk}" + f", f{inst.operands.fcond}"

        if inst.instruction_def.format == EncodingFormat.FFFC:
            result += f"f{inst.operands.fd}" + f", f{inst.operands.fj}" + f", f{inst.operands.fk}" + f", c{inst.operands.ca}"

        if inst.instruction_def.format == EncodingFormat.FR:
            result += f"f{inst.operands.fd}" + f", r{inst.operands.rj}"

        if inst.instruction_def.format == EncodingFormat.RF:
            result += f"r{inst.operands.rd}" + f", f{inst.operands.fj}"

        if inst.instruction_def.format == EncodingFormat.FCSRD_R:
            result += f"f{inst.operands.fcsrd}" + f", r{inst.operands.rj}"

        if inst.instruction_def.format == EncodingFormat.R_FCSRS:
            result += f"r{inst.operands.rd}" + f", f{inst.operands.fcsrs}"

        if inst.instruction_def.format == EncodingFormat.CF:
            result += f"c{inst.operands.cd}" + f", f{inst.operands.fj}"

        if inst.instruction_def.format == EncodingFormat.FC:
            result += f"f{inst.operands.fd}" + f", c{inst.operands.cj}"

        if inst.instruction_def.format == EncodingFormat.CR:
            result += f"c{inst.operands.cd}" + f", r{inst.operands.rj}"

        if inst.instruction_def.format == EncodingFormat.RC:
            result += f"r{inst.operands.rd}" + f", c{inst.operands.cj}"

        if inst.instruction_def.format == EncodingFormat.FRR:
            result += f"f{inst.operands.fd}" + f", r{inst.operands.rj}" + f", r{inst.operands.rk}"

        if inst.instruction_def.format == EncodingFormat.FR_I12:
            result += f"f{inst.operands.fd}" + f", r{inst.operands.rj}" + f", {inst.operands.imm}"

        if inst.instruction_def.format == EncodingFormat.R_OFFS21:
            result += f"{inst.operands.offs_h}" + f", r{inst.operands.rj}" + f", {inst.operands.offs_l}"

        if inst.instruction_def.format == EncodingFormat.C_OFFS21:
            result += f"{inst.operands.offs_h}" + f", c{inst.operands.cj}" + f", {inst.operands.offs_l}"

        if inst.instruction_def.format == EncodingFormat.OFFS26:
            result += f"{inst.operands.offs_h}" + f", {inst.operands.offs_l}"

        if inst.instruction_def.format == EncodingFormat.RR_OFFS16:
            result += f"r{inst.operands.rd}" + f", r{inst.operands.rj}" + f", 0x{inst.operands.offs:x}"

        if inst.instruction_def.format == EncodingFormat.R_CSR:
            result += f"r{inst.operands.rd}" + f", c{inst.operands.csr}"

        if inst.instruction_def.format == EncodingFormat.RR_CSR:
            result += f"r{inst.operands.rd}" + f", r{inst.operands.rj}" + f", c{inst.operands.csr}"

        if inst.instruction_def.format == EncodingFormat.EMPTY:
            result += "[no operands]"

        if inst.instruction_def.format == EncodingFormat.I_RR:
            result += f"0x{inst.operands.imm:x}" + f", r{inst.operands.rj}" + f", r{inst.operands.rk}"

        if inst.instruction_def.format == EncodingFormat.COP_R_I:
            result += f"c{inst.operands.cop}" + f", r{inst.operands.rj}" + f", {inst.operands.imm}"

        if inst.instruction_def.format == EncodingFormat.J_I:
            result += f"r{inst.operands.rj}" + f", 0x{inst.operands.imm:x}"

        if inst.instruction_def.format == EncodingFormat.VV:
            result += f"{inst.operands.vd}" + f", {inst.operands.vj}"

        if inst.instruction_def.format == EncodingFormat.CV:
            result += f"c{inst.operands.cd}" + f", {inst.operands.vj}"

        if inst.instruction_def.format == EncodingFormat.VVV:
            result += f"{inst.operands.vd}" + f", {inst.operands.vj}" + f", {inst.operands.vk}"

        if inst.instruction_def.format == EncodingFormat.VV_UI1:
            result += f"{inst.operands.vd}" + f", {inst.operands.vj}" + f", 0x{inst.operands.imm:x}"

        if inst.instruction_def.format == EncodingFormat.VV_UI2:
            result += f"{inst.operands.vd}" + f", {inst.operands.vj}" + f", 0x{inst.operands.imm:x}"

        if inst.instruction_def.format == EncodingFormat.VV_UI3:
            result += f"{inst.operands.vd}" + f", {inst.operands.vj}" + f", 0x{inst.operands.imm:x}"

        if inst.instruction_def.format == EncodingFormat.VV_UI4:
            result += f"{inst.operands.vd}" + f", {inst.operands.vj}" + f", 0x{inst.operands.imm:x}"

        if inst.instruction_def.format == EncodingFormat.VV_UI5:
            result += f"{inst.operands.vd}" + f", {inst.operands.vj}" + f", 0x{inst.operands.imm:x}"

        if inst.instruction_def.format == EncodingFormat.VV_UI6:
            result += f"{inst.operands.vd}" + f", {inst.operands.vj}" + f", 0x{inst.operands.imm:x}"

        if inst.instruction_def.format == EncodingFormat.VV_UI7:
            result += f"{inst.operands.vd}" + f", {inst.operands.vj}" + f", 0x{inst.operands.imm:x}"

        if inst.instruction_def.format == EncodingFormat.VV_UI8:
            result += f"{inst.operands.vd}" + f", {inst.operands.vj}" + f", 0x{inst.operands.imm:x}"

        if inst.instruction_def.format == EncodingFormat.VV_I5:
            result += f"{inst.operands.vd}" + f", {inst.operands.vj}" + f", {inst.operands.imm}"

        if inst.instruction_def.format == EncodingFormat.VVVV:
            result += f"{inst.operands.vd}" + f", {inst.operands.vj}" + f", {inst.operands.vk}" + f", {inst.operands.va}"

        if inst.instruction_def.format == EncodingFormat.VVV_FCOND:
            result += f"{inst.operands.vd}" + f", {inst.operands.vj}" + f", {inst.operands.vk}" + f", f{inst.operands.fcond}"

        if inst.instruction_def.format == EncodingFormat.VR_UI4:
            result += f"{inst.operands.vd}" + f", r{inst.operands.rj}" + f", 0x{inst.operands.imm:x}"

        if inst.instruction_def.format == EncodingFormat.VR_UI3:
            result += f"{inst.operands.vd}" + f", r{inst.operands.rj}" + f", 0x{inst.operands.imm:x}"

        if inst.instruction_def.format == EncodingFormat.VR_UI2:
            result += f"{inst.operands.vd}" + f", r{inst.operands.rj}" + f", 0x{inst.operands.imm:x}"

        if inst.instruction_def.format == EncodingFormat.VR_UI1:
            result += f"{inst.operands.vd}" + f", r{inst.operands.rj}" + f", 0x{inst.operands.imm:x}"

        if inst.instruction_def.format == EncodingFormat.RV_UI4:
            result += f"r{inst.operands.rd}" + f", {inst.operands.vj}" + f", 0x{inst.operands.imm:x}"

        if inst.instruction_def.format == EncodingFormat.RV_UI3:
            result += f"r{inst.operands.rd}" + f", {inst.operands.vj}" + f", 0x{inst.operands.imm:x}"

        if inst.instruction_def.format == EncodingFormat.RV_UI2:
            result += f"r{inst.operands.rd}" + f", {inst.operands.vj}" + f", 0x{inst.operands.imm:x}"

        if inst.instruction_def.format == EncodingFormat.RV_UI1:
            result += f"r{inst.operands.rd}" + f", {inst.operands.vj}" + f", 0x{inst.operands.imm:x}"

        if inst.instruction_def.format == EncodingFormat.VR:
            result += f"{inst.operands.vd}" + f", r{inst.operands.rj}"

        if inst.instruction_def.format == EncodingFormat.VVR:
            result += f"{inst.operands.vd}" + f", {inst.operands.vj}" + f", r{inst.operands.rk}"

        if inst.instruction_def.format == EncodingFormat.VR_I9:
            result += f"{inst.operands.vd}" + f", r{inst.operands.rj}"

        if inst.instruction_def.format == EncodingFormat.VR_I10:
            result += f"{inst.operands.vd}" + f", r{inst.operands.rj}"

        if inst.instruction_def.format == EncodingFormat.VR_I11:
            result += f"{inst.operands.vd}" + f", r{inst.operands.rj}"

        if inst.instruction_def.format == EncodingFormat.VR_I12:
            result += f"{inst.operands.vd}" + f", r{inst.operands.rj}" + f", {inst.operands.imm}"

        if inst.instruction_def.format == EncodingFormat.VR_I8I1:
            result += f"{inst.operands.vd}" + f", r{inst.operands.rj}" + f", {inst.operands.imm2}"

        if inst.instruction_def.format == EncodingFormat.VR_I8I2:
            result += f"{inst.operands.vd}" + f", r{inst.operands.rj}" + f", {inst.operands.imm2}"

        if inst.instruction_def.format == EncodingFormat.VR_I8I3:
            result += f"{inst.operands.vd}" + f", r{inst.operands.rj}" + f", {inst.operands.imm2}"

        if inst.instruction_def.format == EncodingFormat.VR_I8I4:
            result += f"{inst.operands.vd}" + f", r{inst.operands.rj}" + f", {inst.operands.imm}" + f", {inst.operands.imm2}"

        if inst.instruction_def.format == EncodingFormat.VR_I8I2X:
            result += f"{inst.operands.vd}" + f", r{inst.operands.rj}" + f", {inst.operands.imm2}"

        if inst.instruction_def.format == EncodingFormat.VR_I8I3X:
            result += f"{inst.operands.vd}" + f", r{inst.operands.rj}" + f", {inst.operands.imm2}"

        if inst.instruction_def.format == EncodingFormat.VR_I8I4X:
            result += f"{inst.operands.vd}" + f", r{inst.operands.rj}" + f", {inst.operands.imm2}"

        if inst.instruction_def.format == EncodingFormat.VR_I8I5X:
            result += f"{inst.operands.vd}" + f", r{inst.operands.rj}" + f", {inst.operands.imm}" + f", {inst.operands.imm2}"

        if inst.instruction_def.format == EncodingFormat.VRR:
            result += f"{inst.operands.vd}" + f", r{inst.operands.rj}" + f", r{inst.operands.rk}"

        if inst.instruction_def.format == EncodingFormat.V_I13:
            result += f"{inst.operands.vd}" + f", 0x{inst.operands.imm:x}"

        return result

    def disassemble(self, encoded: int, addr: int) -> Optional[Instruction]:
        for definition in self.instruction_defs:
            if (encoded & definition.mask) == definition.opcode:
                ops = self.decode_operands(encoded, definition.format)
                return Instruction(definition, ops)
        return None

    def assemble(self, instruction: Instruction) -> int:
        return self.encode_operands(
            instruction.instruction_def.opcode,
            instruction.operands,
            instruction.instruction_def.format
        )

    def get_all_operand_types(self) -> Set[str]:
        operands = set()
        operands.update(['rd', 'rj', 'rk', 'fd', 'fj', 'fk', 'fa'])
        operands.update(['cd', 'cj', 'ca', 'imm', 'offs', 'sa'])
        operands.update(['hint', 'csr', 'cop', 'ms', 'ls', 'fcond'])
        operands.update(['fcsrd', 'fcsrs'])
        return operands