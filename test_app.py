import unittest
import app


class TestApp(unittest.TestCase):

    def setUp(self):
        for lop_hoc in app.lop:
            lop_hoc["ds_sv"].clear()

    def test_hoc_phi(self):
        self.assertEqual(app.HOC_PHI, 20000)

    def test_co_du_ba_lop(self):
        self.assertEqual(len(app.lop), 3)

    def test_thong_tin_lop_ban_dau(self):
        self.assertEqual(app.lop[0]["ma"], "L01")
        self.assertEqual(app.lop[1]["ma"], "L02")
        self.assertEqual(app.lop[2]["ma"], "L03")

    def test_cac_chuc_nang_ton_tai(self):
        self.assertTrue(callable(app.dang_ky))
        self.assertTrue(callable(app.xem_lop))
        self.assertTrue(callable(app.chuyen_lop))


if __name__ == "__main__":
    unittest.main()
    