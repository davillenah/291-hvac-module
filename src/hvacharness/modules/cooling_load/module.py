"""Plugin facade of the cooling load of the spaces."""
from dataclasses import dataclass
from pathlib import Path

from hvacharness.contracts.envelope import Output
from hvacharness.core import language
from hvacharness.core.formatting import compact
from hvacharness.core.module import Module
from hvacharness.core.storage import read_json
from hvacharness.modules.cooling_load import domain, parameters

HERE = Path(__file__).parent
PARTS = ("conduction", "solar", "people", "lighting", "equipment", "infiltration", "ventilation")


def words():
    return read_json(HERE / f"words.{language.current()}.json")


def _r(value, digits=1):
    return compact(round(value, digits))


@dataclass(frozen=True)
class Load:
    space: object
    parts: dict  # part -> (sensible, latent) in W
    ventilation_ls: float
    supply_ls: float

    @property
    def sensible(self):
        return sum(s for s, _ in self.parts.values())

    @property
    def latent(self):
        return sum(l for _, l in self.parts.values())


class CoolingLoadModule(Module):
    def parse(self, raw):
        return parameters.parse(raw)

    def compute(self, p, requirements):
        air = domain.air(p.density, p.cp, p.hfg)
        return tuple(self._load(p, air, s) for s in p.spaces)

    @staticmethod
    def _load(p, air, s):
        dt, dw = p.t_out_c - p.t_in_c, p.w_out - p.w_in
        conduction = sum(domain.conduction(x.u, x.area_m2, dt if x.delta_t_k is None else x.delta_t_k) for x in s.surfaces)
        solar = sum(domain.solar(x.area_m2, x.shgc, p.solar_peak[x.orientation]) for x in s.surfaces if x.kind == "window")
        vent = domain.ventilation_ls(s.occupants, s.area_m2, *p.ventilation[s.use])
        parts = {"conduction": (conduction, 0.0), "solar": (solar, 0.0),
                 "people": (s.occupants * p.person_sensible_w, s.occupants * p.person_latent_w),
                 "lighting": (s.area_m2 * s.lighting_w_m2 * p.lighting_use_factor, 0.0), "equipment": (s.area_m2 * s.equipment_w_m2, 0.0),
                 "infiltration": domain.flows(air, domain.infiltration_ls(s.area_m2 * s.height_m, s.infiltration_ach), dt, dw),
                 "ventilation": domain.flows(air, vent, dt, dw)}
        sensible = sum(v for v, _ in parts.values())
        return Load(s, parts, vent, domain.supply_ls(air, sensible, p.supply_delta_t_k))

    def outputs(self, p, r):
        rows = [dict(space=x.space.id, sensible_w=round(x.sensible, 1), latent_w=round(x.latent, 1), total_w=round(x.sensible + x.latent, 1),
                     supply_ls=round(x.supply_ls, 1), ventilation_ls=round(x.ventilation_ls, 1)) for x in r]
        total = dict(sensible_w=round(sum(x.sensible for x in r), 1), latent_w=round(sum(x.latent for x in r), 1),
                     supply_ls=round(sum(x.supply_ls for x in r), 1), ventilation_ls=round(sum(x.ventilation_ls for x in r), 1))
        total["total_w"] = round(total["sensible_w"] + total["latent_w"], 1)
        return [Output("hvac.space_loads", rows, "-"), Output("hvac.total_load", total, "-")]

    def markers(self, p, r):
        w = words()
        parts = [w["parts_header"], "|---|" + "---|" * (len(PARTS) + 1)]
        parts += [f"| {x.space.name} | " + " | ".join(_r(sum(x.parts[k]), 0) for k in PARTS) + f" | {_r(x.sensible + x.latent, 0)} |" for x in r]
        totals = [w["totals_header"], "|---|---|---|---|---|---|---|"]
        totals += [f"| {x.space.name} | {_r(x.sensible, 0)} | {_r(x.latent, 0)} | {_r((x.sensible + x.latent) / 1000, 2)} | "
                   f"{_r(x.sensible / (x.sensible + x.latent), 2) if x.sensible + x.latent else '-'} | {_r(x.supply_ls)} | {_r(x.ventilation_ls)} |" for x in r]
        total = sum(x.sensible + x.latent for x in r)
        air = domain.air(p.density, p.cp, p.hfg)
        return {"T_OUT": _r(p.t_out_c), "T_IN": _r(p.t_in_c), "W_OUT": _r(p.w_out, 4), "W_IN": _r(p.w_in, 4), "SUPPLY_DT": _r(p.supply_delta_t_k),
                "DENSITY": _r(p.density, 3), "CP": _r(p.cp, 3), "HFG": _r(p.hfg, 0), "C_SENSIBLE": _r(air.sensible, 3), "C_LATENT": _r(air.latent, 0),
                "SOURCE": p.source, "SPACES": str(len(r)), "TABLE_PARTS": "\n".join(parts), "TABLE_TOTALS": "\n".join(totals),
                "TOTAL_KW": _r(total / 1000, 2), "SUPPLY_TOTAL": _r(sum(x.supply_ls for x in r)), "VENT_TOTAL": _r(sum(x.ventilation_ls for x in r)),
                "OPEN_MATTERS": "\n".join(f"- {m}" for m in self._matters(p, r, w))}

    @staticmethod
    def _matters(p, r, w):
        found = [w["matters"]["typical"]]
        found += [w["matters"]["heat_loss"].format(space=x.space.name) for x in r if x.sensible < 0]
        return found + [w["matters"]["method"]]

    def serialize(self, p, r):
        return dict(spaces=[dict(space=x.space.id, parts={k: [round(a, 2), round(b, 2)] for k, (a, b) in x.parts.items()}) for x in r])
