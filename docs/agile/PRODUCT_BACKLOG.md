# Product backlog

Macro backlog: one line per epic. Each epic has its PRD with the stories; the stories enter the sprint backlog only when
the epic is started. `CHG` is a change left open by an earlier modification. Priority: 1 highest. Status: open,
in progress, blocked, done. No project data here.

Scope: hvac engineering harness. One discipline is finished before the next starts.

## Epics
| ID | Epic | Goal | PRD | Priority | Status |
|---|---|---|---|---|---|
| EP-001 | Foundation | Engine ready and the shared facts of every hvac study in one design basis, fed by standards data. | `docs/specs/epics/EP-001-foundation.md` | 1 | in progress |
| EP-002 | Thermal loads | Compute heating and cooling loads of every space. | `docs/specs/epics/EP-002-thermal-loads.md` | 1 | in progress |
| EP-003 | Air distribution and ventilation | Size ducts, fans and air flows. | `docs/specs/epics/EP-003-air-distribution-and-ventilation.md` | 2 | open |
| EP-004 | Refrigeration and equipment | Select the plant that serves the loads. | `docs/specs/epics/EP-004-refrigeration-and-equipment.md` | 2 | open |
| EP-005 | Deliverables | Issue the documents of the discipline in Spanish and English, rebuilt from templates on every run. | `docs/specs/epics/EP-005-deliverables.md` | 3 | open |
| EP-006 | Contracts and integration | Exchange data with the other harnesses only through the versioned communication contract. | `docs/specs/epics/EP-006-contracts-and-integration.md` | 2 | open |

## Changes
| ID | Change | Impact | Paths | Priority | Status |
|---|---|---|---|---|---|
| CHG-001 | `cooling-load` (HVAC-MC-01) ported from EPC-291: steady cooling load at one design hour per space, supply and outdoor air. Still open: no standard in the library for design conditions, gains or ventilation rates (all declared by the project as typical values to confirm); no thermal mass or hour-by-hour balance; no heating load. | First loads exist for ducts and plant; every typical value waits for a source. | `src/hvacharness/modules/cooling_load/` | 1 | in progress 2026-12-15: the owner chose ASHRAE 62.1 (outdoor air rates), ASHRAE Fundamentals (outdoor design conditions) and SMACNA (duct sizing and pressure loss) as the base standards. None is in the library yet: rates and design conditions stay project inputs with their source. The outdoor design conditions of a site are project data and go in the project, not here. |
| CHG-002 | Manufacturer documentation consistency step (first input step of a real project): cross-check every format of each file (xml, docx or odt, DXF of piping and wiring), its internal name, date and duplicates by hash; detect the format by signature, not by extension; an "x" prefix means nothing; read the xml files and take the axis range from the file name; count units by geometry and by label, separate plan from sections, read the system text, compare totals with the designer's count; warn when drawing and manufacturer counts differ; mark the files already assigned. The project wrote its own scripts (found on a real project, error log of 2026-12-16, E-091, E-092, E-098, E-101 to E-103) | wrong unit counts reach the electrical loads | new module, `docs/specs/` | 1 | open |
| CHG-003 | Publish the electrical data of every unit as the load list of the low-voltage harness: rated current or minimum circuit ampacity per module, phases and voltage, and where each value comes from (wiring diagram of the maker, nameplate, catalogue); the project read them by hand from the maker's wiring diagrams (found on a real project, improvement analysis of 2026-12-18, D1, section 13; E-074, E-101, E-103) | loads typed by hand in the electrical design | `src/hvacharness/modules/` | 2 | open |
