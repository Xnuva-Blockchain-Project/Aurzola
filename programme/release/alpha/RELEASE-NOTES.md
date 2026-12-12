# Aurzola Christmas Alpha — proposed v1.0.0-alpha.1

Experimental public mainnet alpha. Not a production release.

**Quantum Shield is scheduled at block 15,000; not yet active.** Protected receiving and spending are unavailable until confirmed activation and synchronization safeguards pass. Aurzola continues the historical Europa blockchain under pure proof of work. Historical difficulty and consensus are unchanged. ASIC recovery is deferred. If the chain remains stalled, ordinary transactions may remain unconfirmed indefinitely. RandomX is scheduled at 19,000; historical restitution is scheduled at 18,000.

**Warning:** This software operates on a real network with real AUZV. Defects may cause permanent loss. Back up existing wallets securely, keep original copies, and use only funds you can afford to lose. Never expose RPC to the internet. This is not a guarantee of complete quantum immunity. Official production qualification is still outstanding.

Candidate source: ccb29c935ed55e226eabcd4d660f862bebc84b15
Build evidence: https://github.com/Xnuva-Blockchain-Project/Aurzola/actions/runs/49005450972
Packaging and smoke scripts adapted from Uminta 12885408b66b1bc92c16639403e87c46bbafef59.

Release together: Ubuntu x86-64, Windows x86-64, Apple Silicon macOS ARM64. Do not publish a partial set. Windows packages use the non-IPC build. macOS is ad-hoc signed, not Apple-notarized; Gatekeeper may restrict startup. Linux requires runtime prerequisites as documented by the qualification workflow. Check SHA256SUMS before using any package.

Publication checklist: exact package hashes, all three native smoke results, focused refusal-path evidence, independent canonical sync evidence, coordinated pre-activation validator/miner upgrade plan, current activation and stall disclosure. The full cryptographic qualification inherited from Uminta is not repeated. No official production release or mining recovery is authorised by this document.
