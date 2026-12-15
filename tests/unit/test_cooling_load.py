"""HVAC-MC-01: cooling load of the spaces."""
import copy
import json
import unittest

from hvacharness.core import language
from hvacharness.core.errors import ParameterError
from hvacharness.modules.cooling_load.module import CoolingLoadModule
from tests.support import EXAMPLES

RAW = json.loads((EXAMPLES / "office-floor" / "inputs" / "cooling-load.json").read_text(encoding="utf-8"))


def changed(change):
    raw = copy.deepcopy(RAW)
    change(raw)
    return raw


class CoolingLoadTest(unittest.TestCase):
    def setUp(self):
        self.module = CoolingLoadModule()

    def loads(self, raw=RAW):
        p = self.module.parse(raw)
        return p, self.module.compute(p, {})

    def test_each_heat_flow_follows_its_formula(self):
        _, (office, _) = self.loads()
        self.assertAlmostEqual(office.parts["conduction"][0], 0.8 * 45 * 11 + 3 * 18 * 11 + 0.5 * 120 * 18)
        self.assertAlmostEqual(office.parts["solar"][0], 18 * 0.4 * 500)
        self.assertAlmostEqual(office.ventilation_ls, 12 * 2.5 + 120 * 0.3)
        sensible, latent = office.parts["ventilation"]
        self.assertAlmostEqual(sensible, 1.2 * 1.006 * 66 * 11)
        self.assertAlmostEqual(latent, 1.2 * 2501 * 66 * (0.0150 - 0.0093))

    def test_the_supply_air_removes_the_sensible_load(self):
        _, loads = self.loads()
        for x in loads:
            self.assertAlmostEqual(x.supply_ls * 1.2 * 1.006 * 10, x.sensible)

    def test_undeclared_uses_and_orientations_are_refused(self):
        bad_use = changed(lambda r: r["spaces"][0].update(use="lab"))
        bad_face = changed(lambda r: r["spaces"][0]["envelope"][1].update(orientation="NE"))
        for raw in (bad_use, bad_face):
            with self.subTest(raw=raw["spaces"][0]["use"]), self.assertRaises(ParameterError):
                self.module.parse(raw)

    def test_a_space_that_loses_heat_is_said_in_both_languages(self):
        cold = changed(lambda r: r["design"].update(t_out_c=0, w_out_kg_kg=0.003))
        p, loads = self.loads(cold)
        for code in ("es", "en"):
            with self.subTest(language=code), language.use(code):
                text = self.module.markers(p, loads)["OPEN_MATTERS"]
                self.assertIn("Sala de reuniones", text)
        self.assertEqual(min(x.supply_ls for x in loads), 0)


if __name__ == "__main__":
    unittest.main()
