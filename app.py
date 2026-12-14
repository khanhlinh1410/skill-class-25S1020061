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
    tong_hoc_phi = 0

    for lop_hoc in lop:
        so_sinh_vien = len(lop_hoc["ds_sv"])

        print(
            f"Mã lớp: {lop_hoc['ma']} | "
            f"Tên lớp: {lop_hoc['ten']} | "
            f"Sĩ số: {so_sinh_vien}/{lop_hoc['si_so']}"
        )

        tong_hoc_phi += so_sinh_vien * HOC_PHI

    return tong_hoc_phi

def chuyen_lop(ma_sv, lop_cu, lop_moi):
    lop_cu_obj = None
    lop_moi_obj = None

    for lop_hoc in lop:
        if lop_hoc["ma"] == lop_cu:
            lop_cu_obj = lop_hoc
        if lop_hoc["ma"] == lop_moi:
            lop_moi_obj = lop_hoc

    if lop_cu_obj is None or lop_moi_obj is None:
        return False

    if ma_sv not in lop_cu_obj["ds_sv"]:
        return False

    if ma_sv in lop_moi_obj["ds_sv"]:
        return False

    if len(lop_moi_obj["ds_sv"]) >= lop_moi_obj["si_so"]:
        return False

    lop_cu_obj["ds_sv"].remove(ma_sv)
    lop_moi_obj["ds_sv"].append(ma_sv)

    return True


if __name__ == "__main__":
    print("Đăng ký lớp kỹ năng")