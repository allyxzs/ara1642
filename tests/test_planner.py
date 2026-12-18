
import json, pathlib, sys, unittest
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "src"))
from method_planner.core import analyze, DEMO_INPUT, grafico_svg
from method_planner.web import I18N, PAGE
ROOT = pathlib.Path(__file__).resolve().parent.parent
class Core(unittest.TestCase):
    def test_demo_complete(self):
        r = analyze(DEMO_INPUT)
        self.assertEqual(r["metrics"][0]["value"], "100")
        self.assertEqual(r["metrics"][2]["value"], "24")
        self.assertEqual(r["verdictKey"], "strong")
    def test_missing_pieces_flagged(self):
        r = analyze({"question": "Why?"})
        self.assertLess(r["score"], 55); self.assertGreater(int(r["metrics"][3]["value"]), 4)
    def test_rejects_non_object(self):
        with self.assertRaises(ValueError): analyze([1,2])
    def test_grafico_deterministic(self):
        self.assertEqual(grafico_svg(), grafico_svg()); self.assertTrue(grafico_svg().startswith("<svg"))
class I18n(unittest.TestCase):
    def test_same_keys(self):
        en = sorted(I18N["en"])
        self.assertEqual(sorted(I18N["pt"]), en); self.assertEqual(sorted(I18N["es"]), en)
        for lg in I18N.values():
            for v in lg.values(): self.assertTrue(v)
    def test_page_selector_and_storage(self):
        for s in ('data-lang="en"','data-lang="pt"','data-lang="es"',"localStorage",'lang="en"'):
            self.assertIn(s, PAGE)
    def test_readmes_link_each_other(self):
        for f in ("README.md","README.pt-BR.md","README.es.md"):
            t = (ROOT/f).read_text(encoding="utf-8")
            for l in ("README.md","README.pt-BR.md","README.es.md"): self.assertIn(l, t)
if __name__ == "__main__": unittest.main()
