"""The basic cooling-load method: steady heat flows at the design hour, in W. Pure.

Ported from EPC-291 (`calculation/hvac`, ADR 0006). The air coefficients come from the air the project declares:
sensible rho * cp and latent rho * hfg, both per L/s (rho in kg/m3, cp and hfg in kJ/kg).
"""
from dataclasses import dataclass


@dataclass(frozen=True)
class Air:
    sensible: float  # W per (L/s) per K
    latent: float  # W per (L/s) per (kg water / kg dry air)


def air(density_kg_m3, cp_kj_kg_k, hfg_kj_kg):
    return Air(density_kg_m3 * cp_kj_kg_k, density_kg_m3 * hfg_kj_kg)


def conduction(u, area, delta_t):
    return u * area * delta_t


def solar(area, shgc, peak_w_m2):
    return area * shgc * peak_w_m2


def flows(a, flow_ls, delta_t, delta_w):
    """(sensible, latent) carried by an outdoor air flow."""
    return a.sensible * flow_ls * delta_t, a.latent * flow_ls * delta_w


def infiltration_ls(volume_m3, ach):
    return volume_m3 * ach / 3.6


def ventilation_ls(occupants, area, per_person_ls, per_m2_ls):
    return occupants * per_person_ls + area * per_m2_ls


def supply_ls(a, sensible_w, supply_delta_t):
    return max(0.0, sensible_w) / (a.sensible * supply_delta_t)
