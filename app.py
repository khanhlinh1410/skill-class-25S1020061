HOC_PHI = 20000

lop = [
    {"ma": "L01", "ten": "Kỹ năng thuyết trình", "si_so": 2, "ds_sv": []},
    {"ma": "L02", "ten": "Tiếng Anh giao tiếp", "si_so": 3, "ds_sv": []},
    {"ma": "L03", "ten": "Thiết kế đồ họa", "si_so": 2, "ds_sv": []},
]


def dang_ky(ma_lop, ma_sv):
    for lop_hoc in lop:
        if lop_hoc["ma"] == ma_lop:
            if ma_sv in lop_hoc["ds_sv"]:
                return False

            if len(lop_hoc["ds_sv"]) >= lop_hoc["si_so"]:
                return False

            lop_hoc["ds_sv"].append(ma_sv)
            return True

    return False


def xem_lop():
    pass


def chuyen_lop(ma_sv, lop_cu, lop_moi):
    pass


if __name__ == "__main__":
    print("Đăng ký lớp kỹ năng")