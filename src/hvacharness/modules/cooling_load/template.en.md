# Introduction

This document works out the sensible and latent cooling load of each space at the design hour, the supply air flow that removes it and the outdoor air the space needs.

# Design data

Design conditions: outdoor @@T_OUT@@ °C and @@W_OUT@@ kg of water per kg of dry air; indoor @@T_IN@@ °C and @@W_IN@@ kg/kg. The air is supplied @@SUPPLY_DT@@ K colder than the space. The air has a density of @@DENSITY@@ kg/m³, a specific heat of @@CP@@ kJ/(kg·K) and a heat of vaporisation of @@HFG@@ kJ/kg. The typical values (gains per person, solar peaks, outdoor air rates of each use) come from: @@SOURCE@@. @@SPACES@@ spaces are worked out, with the envelope, occupancy, lighting and equipment the project declares.

# General calculation methodology

Each heat flow is taken as steady at the design hour:

$$Q_{cond} = U \, A \, \Delta T \qquad Q_{solar} = A \, SHGC \, I \qquad Q_{s,air} = C_s \, \dot V \, \Delta t \qquad Q_{l,air} = C_l \, \dot V \, \Delta w$$

Where:

- $U$, $A$: transmittance in W/(m²·K) and area in m² of each surface; $\Delta T$, the outdoor-indoor difference unless the project declares another.
- $SHGC$, $I$: solar heat gain coefficient of the window and peak irradiance of its orientation, in W/m².
- $\dot V$: outdoor air flow, in L/s: the infiltration, $\dot V = n \, V / 3.6$ with $n$ air changes per hour and $V$ the volume, and the ventilation, per person plus per m².
- $C_s = \rho \, c_p$ = @@C_SENSIBLE@@ W/(L/s·K) and $C_l = \rho \, h_{fg}$ = @@C_LATENT@@ W/(L/s) per kg/kg, from the declared properties of the air.

People give sensible and latent heat; lighting and equipment, sensible heat per m². The supply flow is $\dot V_s = Q_s / (C_s \, \Delta t_s)$.

# Calculation

@@TABLE_PARTS@@

# Results

@@TABLE_TOTALS@@

The total load of the whole is @@TOTAL_KW@@ kW, with @@SUPPLY_TOTAL@@ L/s of supply air and @@VENT_TOTAL@@ L/s of outdoor air.

# Conclusions

@@OPEN_MATTERS@@

# References

- Basic steady cooling-load method, ported from the HVAC calculation engine of the EPC-291 platform.
- Air properties and typical values declared by the project.

# Annexes

## Annex A - Input data

The input data are the design conditions, the air properties, the typical values with their source and, for each space, its use, its area, its height, its occupancy, the lighting and equipment densities, the infiltration air changes and its envelope.
