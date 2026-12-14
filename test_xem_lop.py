import unittest
from app import dang_ky, xem_lop, lop, HOC_PHI


class KiemThuXemLop(unittest.TestCase):

    def setUp(self):
        for lop_hoc in lop:
            lop_hoc["ds_sv"].clear()

    def test_xem_lop_khi_chua_co_sinh_vien(self):
        self.assertEqual(xem_lop(), 0)

    def test_tinh_tong_hoc_phi(self):
        dang_ky("L01", "SV001")
        dang_ky("L02", "SV002")
        self.assertEqual(xem_lop(), 2 * HOC_PHI)

    def test_hoc_phi_nhieu_sinh_vien_cung_lop(self):
        dang_ky("L01", "SV001")
        dang_ky("L01", "SV002")
        self.assertEqual(xem_lop(), 2 * HOC_PHI)


if __name__ == "__main__":
    unittest.main()
    