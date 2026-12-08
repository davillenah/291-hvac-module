# EP-004 Refrigeration and equipment
Harness: `291-hvac-module` · Priority: 2 · Status: open

## Goal
Select the plant that serves the loads.

## Scope
- Chiller, heat pump and split selection.
- Refrigerant circuit checks.

## Out of scope
What belongs to another harness: it is reached only through the communication contract (rule 9).

## Stories
- [ ] `equipment-selection` module.
- [ ] `refrigeration` module.

## Source in EPC-291
none: written for this harness. Ported once, as in `docs/adr/0006-port-from-epc-291.md`.

## Acceptance
- Every story is done with tests; both languages are generated; no design value is hard-coded.
- Norm values are read from `knowledge/standards` and stay `pending review` until a person approves them.
- The example in `examples/` runs the whole pipeline for what this epic covers (rule 19).
