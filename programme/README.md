# Aurzola (AUZV)

Formerly Europa (ERA) | XNUVA Blockchain Project

**Status — 9 December 2026: Profundus / Transition Release 3 development. Historical RC1 (Frankenstein) was an experimental non-mining release; this development branch is not approved for production.**

Aurzola is the intended modernised identity of the existing pure Proof-of-Work Europa blockchain, inspired by the Roman aureus. The objective is continuity, reliability and independent project-owned development, not a new chain, token sale, re-genesis or coin swap.

## Release objective

The modernisation programme targets a fully qualified production release because legacy Europa reliability issues affect wallets, nodes, treasury and explorer operations. Internal experimental builds are intermediate milestones, not the finishing point. No production cutover or RandomX mainnet activation is authorised until applicable Golden Standard gates pass and separate approval is recorded.

## Priorities

Investigate reported disappearing wallet balances, synchronisation and RPC instability, explorer interruptions and treasury accounting problems before changing consensus or wallet logic. These reports are symptoms, not proof that coins were destroyed or that a particular defect exists.

Preserve the historical chain, genesis, legitimate balances, UTXOs, keys, signing domains, network identity, issuance schedule and original monetary policy. Any proposed future consensus change requires separate approval, evidence and forward-only activation planning. The candidate configures RandomX at 19000; do not deploy the candidate or authorise live activation before qualification.

## Development foundations

- [Golden Standard Handbook](https://github.com/Xnuva-Blockchain-Project/Golden-Standard-Modernisation): reliability first, release second.
- [Denzuve experimental reference](https://github.com/Xnuva-Blockchain-Project/Denzuve/releases/tag/v0.9.0-alpha): reusable architecture, not transferable test certification.
- [Shared RandomX engine](https://github.com/Xnuva-Blockchain-Project/Xnuva-RandomX-Engine): exact reviewed dependency pins required.
- [Shared localisation](https://github.com/Xnuva-Blockchain-Project/Localisation): preserve inherited catalogues and attribution.

## Roadmap and evidence

See [initial qualification plan](docs/ROADMAP.md) and [incident investigation protocol](docs/ERA-INVESTIGATION.md). All checkpoints are open until evidence is recorded. Keep the original Europa repository and production infrastructure intact; use isolated disposable test environments. No private keys, wallet backups, RPC credentials or raw sensitive logs belong in this public repository.

## Licence

Project-owned code is MIT licensed; inherited and third-party code retains its original notices and terms. The source import must include provenance and applicable licences.

No new production binaries are approved by this document. No claims of monetary value or production readiness.

Current controlling documents: [technical specification](docs/AURZOLA-TECHNICAL-SPECIFICATION.md), [documentation register](docs/AUZ-R01H-DOCUMENTATION-REGISTER.md) and [Profundus register](docs/AURZOLA-TR3-PROFUNDUS-REGISTER.md). Older dated plans and donor references are evidence, not current release instructions.

**Reliability first. Release second.**
