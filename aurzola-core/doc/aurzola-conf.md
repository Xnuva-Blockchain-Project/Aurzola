# Aurzola configuration (development)

Use `aurzola.conf` with Aurzola Core. The inert package example is `share/examples/aurzola.conf`. The separate `contrib/aurzola/aurzola.conf` is an experimental headless-node example with wallet disabled, not a general wallet or mining configuration.

| Network | P2P | RPC |
|---|---:|---:|
| Europa-compatible mainnet | 11342 | 11341 |
| Isolated regtest | 32337 | 32338 |

Only mainnet and isolated regtest are enabled in this development baseline. Use explicit, separate data directories for development. Keep RPC local; use candidate executable help to verify available options. The configuration example contains no active settings and does not authorize connection to the live network, migration of wallets, or production deployment.

Full help-derived configuration documentation and canonical manuals must be generated and qualified from the eventual release candidate. Bitcoin donor documents are retained for historical reference only.
