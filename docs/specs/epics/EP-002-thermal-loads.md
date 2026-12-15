# EP-002 Thermal loads
Harness: `291-hvac-module` · Priority: 1 · Status: open

## Goal
Compute heating and cooling loads of every space.

## Scope
- Envelope and ventilation loads.
- Internal gains.
- Peak and annual loads.

## Out of scope
What belongs to another harness: it is reached only through the communication contract (rule 9).

## Stories
- [x] `cooling-load` module (CHG-001 keeps what is open).
- [ ] `heating-load` module.

## Source in EPC-291
calculation/hvac. Ported once, as in `docs/adr/0006-port-from-epc-291.md`.

## Acceptance
- Every story is done with tests; both languages are generated; no design value is hard-coded.
- Norm values are read from `knowledge/standards` and stay `pending review` until a person approves them.
- The example in `examples/` runs the whole pipeline for what this epic covers (rule 19).
