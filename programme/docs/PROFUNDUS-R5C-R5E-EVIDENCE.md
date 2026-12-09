> **Dated engineering evidence: read the successive checkpoints in order. Earlier TAO compatibility-alias statements are superseded by the later removal of that compatibility layer; they are not current build instructions.**

# R5C–R5E — module and handbook evidence crosswalk

Baseline c730ddc472d593cabc055b4be216ee121c04a8ba. R5A workflow
46841296326 succeeded. R4 core 46841072774 and GUI 46841073089 were
in progress at review; no new PASS is asserted for them.

## Direct effective module pins (source inspected)

| Module | Revision | Integration |
|---|---|---|
| MOD-01 RandomX | 908a466710c252cc7f19563018d0924f24658d5c | FetchContent, optional XNUVA_ENABLE_RANDOMX |
| MOD-08 Difficulty Resilience | 082379b78a55634a85a5eb6d497cd4ed78207a97 | FetchContent, node includes |
| MOD-04 Mining | 57fbf4ad24149f08f6ff51f7052c195653aabc1f | FetchContent, optional native mining |
| MOD-02 Localisation | 73233b44e093f07a3a43dded29f9fc06cc71d6a2 | Gitlink |

The modern-core gitlink 9be056a8a72b624dae9623b2f7bded92c2a21c91
is historical inventory; the active build root is aurzola-core.
Four in-tree Profundus Quantum Shield candidate libraries are linked
through cmake/profundus.cmake. Their build option is not activation.
The new pin inventory checks direct configured pins only, not resolved
or transitive dependencies, independent module qualification or SBOM.
No pins changed.

## GSH/ERH crosswalk

Reviewed Golden-Standard-Modernisation standards SELECTIVE_INTERNAL_NAMING.md,
MODULAR_FIRST_ENGINEERING.md and SHARED_MODULE_REGISTER.md. Respect
GS-ARCH-001 categories, GS-MOD-001 preference for qualified shared modules
and ERH-02's 17-module count (8 repositories, 9 staged exports).
The nine export repositories remain deferred until the workstation session.
Do not count candidate subcomponents or audit tooling as additional modules.
Do not apply universal prefixes or change chain-specific parameters.
This document is a consumer-side crosswalk, not a change to the handbooks.

## Release decision

ID-01 through ID-06 remain OPEN. R5B findings require actual remediation
and targeted verification; R5C lacks independent export/consumer evidence;
R5D crosswalk is recorded but handbook publication has not changed;
R5E requires the exact integrated core/GUI outcomes, remaining reviewed
dispositions and Golden Standard evidence. Live Quantum Shield requires
separate consensus, wallet, network, activation and sustained operation
qualification. No Phoenix, mainnet, monetary or wallet changes.

## F3R — resolved module evidence and compatibility dispositions

Inspected the active core CMake tree and selected build consumers at
53ea7f208eb3486be8e1e702fd75fd9c0f71056e. Retain the existing R4D
FetchContent key taox_shared_randomx_foundation and three historical
standalone diagnostic filenames/targets as explicit build compatibility
handles, not currency branding. The TAO_ENABLE_RANDOMX alias retains
canonical-option precedence. No pin, dependency target, consensus rule
or runtime name changed. The top-level BitcoinCore CMake project name
remains open pending full downstream consumer review, not an approved
blanket exception.

The final campaign now reuses the existing configured pin inventory and
verifies actual clean, independent Git checkouts for RandomX and Resilience
before and after compilation. It refuses direct source overrides or an
unexpected FetchContent base. GUI campaigns explicitly require shared
Localisation and its exact clean gitlink; initialise that submodule before
running. Headless runs and disabled experimental native mining are recorded
as not enabled, not qualified. This does not establish transitive dependency
integrity, second-consumer compatibility or nine independent module exports.
Fixture qualification pending; no native or release gate closed. F3Q latest
follow-up dispatch had not yet returned visible evidence at intake.

## F3S — canonical generic RandomX identities (supersedes F3R build-handle disposition)

Owner direction: remove active TAO-era naming in favour of XNUVA commonality.
The shared RandomX FetchContent key is now xnuva_shared_randomx_foundation;
old source overrides fail explicitly instead of being silently ignored.
Use fresh build directories. The three standalone executable/build names
are xnuva-randomx-selftest, xnuva-randomx-wrong-seed-test and
xnuva-headerssync-regression. Old diagnostic filenames/targets are removed
from the active build; update external scripts before using Profundus.
Header-sync fields, network processing and affected PoW tests use canonical
neutral headers and namespaces. Existing forwarding headers, old cache
option and optional archive alias remain transitional source/build
compatibility only, not active defaults; remaining legacy consumers need
review before removing these shims. No algorithm, test-vector values,
consensus parameters, dependency pins, wire format or wallet data changed.
Static campaign tests cover canonical names and both override cases;
consolidated native CI builds all three diagnostics and runs pow_tests.
Long diagnostic execution remains for final integrated qualification.
Pending CI; no new module or production gate closure. Phoenix untouched.

## F3T — remove obsolete TAO compatibility layer

Owner directed removal, not indefinite retention. Delete all eleven
forwarding headers under aurzola-core/src/tao (each was inspected and
contained only forwarding declarations). Remove the transitional namespace
aliases in canonical PoW and hashing headers, the old RandomX library alias,
legacy archive name, and the old option translation. Obsolete cache keys now
fail explicitly rather than being mapped or ignored. Use a clean build and
the canonical XNUVA option and FetchContent key. Chain-specific subsidy stays
in aurzola/subsidy.h. Original copyright, licence, repository history and
historical programme records are retained. No algorithm, network, wallet,
activation, dependency pin or monetary rule changed. Add a tracked active
source guard rejecting old include paths, namespace uses, cache translations,
legacy target names and diagnostic field identifiers; the single cache
rejection condition is intentionally allowed. Scope excludes bundled vendor
source and does not assert that every historical mention is gone. Native
build and focused PoW qualification remain mandatory; no result assumed.
