# Introducción

Este documento determina la carga de refrigeración sensible y latente de cada local a la hora de diseño, el caudal de aire de impulsión que la remueve y el aire exterior que el local necesita.

# Datos de diseño

Condiciones de diseño: exterior @@T_OUT@@ °C y @@W_OUT@@ kg de agua por kg de aire seco; interior @@T_IN@@ °C y @@W_IN@@ kg/kg. El aire se impulsa @@SUPPLY_DT@@ K más frío que el local. El aire tiene una densidad de @@DENSITY@@ kg/m³, un calor específico de @@CP@@ kJ/(kg·K) y un calor de vaporización de @@HFG@@ kJ/kg. Los valores típicos (ganancias por persona, picos solares, caudales de aire exterior por uso) provienen de: @@SOURCE@@. Se calculan @@SPACES@@ locales, con los cerramientos, la ocupación, la iluminación y los equipos que declara el proyecto.

# Metodología general de cálculo

Cada flujo de calor se evalúa en régimen estacionario a la hora de diseño:

$$Q_{cond} = U \, A \, \Delta T \qquad Q_{solar} = A \, SHGC \, I \qquad Q_{s,aire} = C_s \, \dot V \, \Delta t \qquad Q_{l,aire} = C_l \, \dot V \, \Delta w$$

Donde:

- $U$, $A$: transmitancia en W/(m²·K) y área en m² de cada cerramiento; $\Delta T$, la diferencia entre exterior e interior salvo que el proyecto declare otra.
- $SHGC$, $I$: coeficiente de ganancia solar de la ventana y pico de radiación de su orientación, en W/m².
- $\dot V$: caudal de aire exterior, en L/s: la infiltración, $\dot V = n \, V / 3{,}6$ con $n$ renovaciones por hora y $V$ el volumen, y la ventilación, por persona más por m².
- $C_s = \rho \, c_p$ = @@C_SENSIBLE@@ W/(L/s·K) y $C_l = \rho \, h_{fg}$ = @@C_LATENT@@ W/(L/s) por kg/kg, de las propiedades del aire declaradas.

Las personas aportan calor sensible y latente; la iluminación y los equipos, calor sensible por m². El caudal de impulsión es $\dot V_s = Q_s / (C_s \, \Delta t_s)$.

# Desarrollo del cálculo

@@TABLE_PARTS@@

# Resultados

@@TABLE_TOTALS@@

La carga total del conjunto es @@TOTAL_KW@@ kW, con @@SUPPLY_TOTAL@@ L/s de aire de impulsión y @@VENT_TOTAL@@ L/s de aire exterior.

# Conclusiones

@@OPEN_MATTERS@@

# Referencias

- Método básico de cargas de refrigeración en régimen estacionario, portado del motor de cálculo de HVAC de la plataforma EPC-291.
- Propiedades del aire y valores típicos declarados por el proyecto.

# Anexos

## Anexo A - Datos de entrada

Los datos de entrada son las condiciones de diseño, las propiedades del aire, los valores típicos con su fuente y, por cada local, su uso, su área, su altura, su ocupación, la densidad de iluminación y de equipos, las renovaciones de infiltración y sus cerramientos.
