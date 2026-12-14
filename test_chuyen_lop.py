import unittest
import app


class TestChuyenLop(unittest.TestCase):

    def setUp(self):
        for lop_hoc in app.lop:
            lop_hoc["ds_sv"] = []

    def test_chuyen_lop_thanh_cong(self):
        app.lop[0]["ds_sv"].append("SV01")

        ket_qua = app.chuyen_lop("SV01", "L01", "L02")

        self.assertTrue(ket_qua)
        self.assertNotIn("SV01", app.lop[0]["ds_sv"])
        self.assertIn("SV01", app.lop[1]["ds_sv"])

    def test_lop_cu_khong_ton_tai(self):
        app.lop[0]["ds_sv"].append("SV01")

        self.assertFalse(app.chuyen_lop("SV01", "L99", "L02"))
        self.assertIn("SV01", app.lop[0]["ds_sv"])

    def test_lop_moi_khong_ton_tai(self):
        app.lop[0]["ds_sv"].append("SV01")

        self.assertFalse(app.chuyen_lop("SV01", "L01", "L99"))
        self.assertIn("SV01", app.lop[0]["ds_sv"])

    def test_sinh_vien_khong_co_trong_lop_cu(self):
        self.assertFalse(app.chuyen_lop("SV01", "L01", "L02"))

    def test_lop_moi_da_day(self):
        app.lop[0]["ds_sv"].append("SV01")
        app.lop[1]["ds_sv"] = ["SV02", "SV03", "SV04"]

        self.assertFalse(app.chuyen_lop("SV01", "L01", "L02"))
        self.assertIn("SV01", app.lop[0]["ds_sv"])

    def test_sinh_vien_da_co_trong_lop_moi(self):
        app.lop[0]["ds_sv"].append("SV01")
        app.lop[1]["ds_sv"].append("SV01")

        self.assertFalse(app.chuyen_lop("SV01", "L01", "L02"))
        self.assertIn("SV01", app.lop[0]["ds_sv"])


if __name__ == "__main__":
    unittest.main()