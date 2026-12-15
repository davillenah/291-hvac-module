"""Design conditions, the air, the typical values and the spaces. Every value is declared by the project: the typical
values of the old engine (people, solar peaks, ventilation rates) are not values of a standard and stay to be confirmed."""
from dataclasses import dataclass

from hvacharness.core.errors import ParameterError
from hvacharness.core.parameters import ParameterReader

KINDS = ("wall", "roof", "floor", "window")


@dataclass(frozen=True)
class Surface:
    kind: str
    u: float
    area_m2: float
    delta_t_k: float  # None: the outdoor-indoor difference
    shgc: float
    orientation: str


@dataclass(frozen=True)
class Space:
    id: str
    name: str
    use: str
    area_m2: float
    height_m: float
    occupants: float
    lighting_w_m2: float
    equipment_w_m2: float
    infiltration_ach: float
    surfaces: tuple


@dataclass(frozen=True)
class Parameters:
    t_out_c: float
    t_in_c: float
    w_out: float
    w_in: float
    supply_delta_t_k: float
    density: float
    cp: float
    hfg: float
    person_sensible_w: float
    person_latent_w: float
    lighting_use_factor: float
    solar_peak: dict
    ventilation: dict
    source: str
    spaces: tuple


def _sub(reader, key):
    return ParameterReader(reader.raw(key), f"{reader._where(key)}")


def _surface(r, peaks):
    kind = r.text("kind")
    if kind not in KINDS:
        raise ParameterError(f"{r._where('kind')}: expected one of {list(KINDS)}, got {kind!r}")
    shgc, orientation = (r.number("shgc", minimum=0, maximum=1), r.text("orientation")) if kind == "window" else (0.0, "")
    if kind == "window" and orientation not in peaks:
        raise ParameterError(f"{r._where('orientation')}: no solar peak declared for {orientation!r}")
    return Surface(kind, r.number("u_w_m2k", minimum=0), r.number("area_m2", minimum=0), r.number("delta_t_k") if r.raw("delta_t_k", None) is not None else None, shgc, orientation)


def _space(r, peaks, uses):
    use = r.text("use")
    if use not in uses:
        raise ParameterError(f"{r._where('use')}: no ventilation rates declared for {use!r}")
    surfaces = tuple(_surface(ParameterReader(s, f"{r._where('envelope')}[{i}]"), peaks) for i, s in enumerate(r.raw("envelope", [])))
    return Space(r.text("id"), r.text("name"), use, r.number("area_m2", minimum=0.1), r.number("height_m", minimum=0.1),
                 r.number("occupants", minimum=0), r.number("lighting_w_m2", minimum=0), r.number("equipment_w_m2", minimum=0),
                 r.number("infiltration_ach", minimum=0), surfaces)


def parse(raw):
    reader = ParameterReader(raw, "cooling-load")
    d, a, t = _sub(reader, "design"), _sub(reader, "air"), _sub(reader, "typical")
    peaks = {k: float(v) for k, v in t.raw("solar_peak_w_m2").items()}
    uses = {k: (float(v["per_person_ls"]), float(v["per_m2_ls"])) for k, v in t.raw("ventilation_ls").items()}
    items = reader.raw("spaces")
    if not isinstance(items, list) or not items:
        raise ParameterError("cooling-load.spaces: expected a non-empty list")
    spaces = tuple(_space(ParameterReader(s, f"cooling-load.spaces[{i}]"), peaks, uses) for i, s in enumerate(items))
    return Parameters(d.number("t_out_c"), d.number("t_in_c"), d.number("w_out_kg_kg", minimum=0), d.number("w_in_kg_kg", minimum=0),
                      d.number("supply_delta_t_k", minimum=0.5), a.number("density_kg_m3", minimum=0.5, maximum=1.5),
                      a.number("cp_kj_kg_k", minimum=0.9, maximum=1.1), a.number("hfg_kj_kg", minimum=2000, maximum=2600),
                      t.number("person_sensible_w", minimum=0), t.number("person_latent_w", minimum=0),
                      t.number("lighting_use_factor", minimum=0, maximum=1), peaks, uses, t.text("source"), spaces)
