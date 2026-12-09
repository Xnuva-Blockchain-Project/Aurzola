# AUZ-R01F — Presentation and operator identity
Baseline: 35d346f7daf10751723797a05a148ded329336bf
Status: dependency inventory received; package configuration selection corrected; candidate build and canonical generated documentation pending.

Confirmed inherited Bitcoin operator materials: share/examples/bitcoin.conf, contrib/init/bitcoind.service and related templates, shell completions, doc/man/bitcoin*.1, contrib/devtools/gen-bitcoin-conf.sh. The configuration example contains Bitcoin chain defaults; the service starts bitcoind; the manuals contain Bitcoin version and RPC port information. Do not deploy them for Aurzola. Existing contrib/aurzola examples retain 11342/11341 and are experimental headless-node examples, not general production deployment approval.

InstallBinaryComponent.cmake requires canonical executable-name manual pages when INSTALL_MAN is enabled; inherited manuals are not a fallback. Retain this gate. Generate canonical documents using actual candidate executable help rather than editing inherited default values by guesswork. Review references before relocating donor assets. Preserve copyright, third-party code, intentional protocol compatibility and Qt translation keys.

Remaining foreign matches are not a zero-match target: intentional negative vectors, historical references, obsolete-option rejection, diagnostic comment anchors and incidental encoded-data matches require classification. Native snapshot generation and compiled tests are deferred to the consolidated qualification.

The operator inventory confirmed the Guix build copied the donor configuration into the package. The build now selects share/examples/aurzola.conf, an inert sample with the original ERA mainnet ports and isolated regtest defaults. The inherited operator documents are marked historical. No package build or production deployment is claimed. Full generated manuals, shell completions, configuration help and packaging qualification remain open.
