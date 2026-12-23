import unittest
from lens import compare, select, check_selection

class ResearchTests(unittest.TestCase):
    def setUp(self):
        self.p = compare("Aster", "2026-07-31")

    def test_cutoff(self):
        self.assertEqual(list(self.p["sources"]), ["A1", "A2"])
        self.assertEqual(self.p["revenue_change_pct"], 10)

    def test_boundary(self):
        self.assertEqual(compare("Aster","2026-10-15")["revenue_change_pct"], -2.27)

    def test_isolation(self):
        self.assertEqual(compare("Birch","2026-07-31")["revenue_change_pct"], -5)

    def test_early(self):
        self.assertEqual(compare("Aster","2026-07-14")["status"], "insufficient evidence")

    def test_topic(self):
        self.assertEqual(select(self.p,"renewals")["A2"], "Renewals slowed in Europe.")

    def test_missing(self):
        with self.assertRaises(ValueError):
            select(self.p,"dividends")

    def test_fabrication(self):
        for key in ["A2","A3"]:
            with self.assertRaises(ValueError):
                check_selection(self.p, {"A1":"Renewals held steady.",key:"Margins doubled."})
