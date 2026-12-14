import unittest
from app import dang_ky, lop


class KiemThuDangKy(unittest.TestCase):

    def setUp(self):
        for lop_hoc in lop:
            lop_hoc["ds_sv"].clear()

    def test_dang_ky_thanh_cong(self):
        self.assertTrue(dang_ky("L01", "SV001"))

    def test_dang_ky_trung(self):
        dang_ky("L01", "SV001")
        self.assertFalse(dang_ky("L01", "SV001"))

    def test_lop_khong_ton_tai(self):
        self.assertFalse(dang_ky("L99", "SV001"))

    def test_lop_da_day(self):
        dang_ky("L01", "SV001")
        dang_ky("L01", "SV002")
        self.assertFalse(dang_ky("L01", "SV003"))


if __name__ == "__main__":
    unittest.main()