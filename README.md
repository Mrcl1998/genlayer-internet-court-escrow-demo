# Escrow Judge — x402 × Internet Court × GenLayer

**An agent pays. The court decides.**

An AI buyer pays an AI seller through an **x402-style payment**. The funds sit
in a **GenLayer intelligent escrow**. The seller delivers; if the buyer
disputes, the **Internet Court** (GenLayer LLM consensus) reads the deal terms
and the delivery in plain language and renders a verdict on-chain:
**release** the funds to the seller, or **refund** the buyer. No human judge.

Built for the GenLayer **"Internet Court: Partner Demo Lab"** (Mission 101).
Partner: **x402** — the HTTP `402 Payment Required` protocol. Here the payment
destination is the escrow contract, not the seller's pocket, so payment is
conditional: the seller only gets paid if it delivers what was agreed.

## What is proven on-chain (not a mock)

`EscrowJudge` is live on **GenLayer Studio Next (chain 61997)** at
[`0xEa2d6eCeA9Ac015A752C569D8b1Fdb86064c862F`](https://explorer-studio-dev.genlayer.com)
(deploy tx `0x1c9c5f3ac687828f72f84fbca643920541850250f654d6e5ace98b26ad0bdc46`).
Three deals ran end-to-end; full tx list in [ONCHAIN_PROOF.md](ONCHAIN_PROOF.md).

- **deal-release-2 → RELEASED.** Terms: a 5-7-5 haiku about a court.
  Delivery: *"Soft rain on the court / validators read the deal / verdict in
  plain words."* Court: *"The delivery is a valid haiku with the correct
  5-7-5 syllable structure about a court, satisfying all explicit deal terms."*
- **deal-refund → REFUNDED.** Terms: a haiku about GenLayer. Delivery: a
  limerick. Court: *"The delivery is a limerick rather than the explicitly
  required 5-7-5 syllable haiku about GenLayer, so the buyer must be refunded."*
- **deal-release (first attempt) → REFUNDED.** The court caught that
  *"Validators agree"* is 6 syllables, not 5 — and refunded. Strict court.

## How it works

```
buyer agent ──402 Payment Required──► seller agent
     │  pays, funds locked in EscrowJudge
     ▼
open_deal(terms) ──► deliver(delivery) ──► dispute()
                                              │
                          gl.vm.run_nondet_unsafe(leader, validators)
                          leader LLM proposes {"release_funds", "reply"}
                          validator LLMs independently re-judge
                          agreed verdict written on-chain → release | refund
```

The contract never trusts a single model call: a leader proposes the verdict
via `gl.nondet.exec_prompt`, validators must independently agree on
`release_funds` before it executes.

## Repo layout

```
contracts/escrow_judge.py   the intelligent contract (py-genlayer)
demo.mjs                    deploy + two deals end-to-end (genlayer-js)
ONCHAIN_PROOF.md            contract address, every tx hash, verdicts
video/                      45s demo video (also attached to the GitHub release)
```

## Run it

```bash
npm install
DEMO_PRIVATE_KEY=0x<your Studio Next test wallet> node demo.mjs
```

Needs a wallet with test GEN on Studio Next (chain 61997). The script deploys
a fresh `EscrowJudge`, runs a release deal and a refund deal, and prints every
tx hash plus the final on-chain state of both deals.

Gotcha learned the hard way: the py-genlayer version in the contract header
matters. `# { "Depends": "py-genlayer:1jb45aa8ynh2a9c9xn3b7qqh8sm5q93hwfp7jqmwsfhh8jpz09h6" }`
is the version supporting `TreeMap` + the `from genlayer import *` /
`gl.Contract` pattern; `py-genlayer:test` deploys but fails at import
(`name 'gl' is not defined`). Fees are also required on this chain — build
them with `estimateTransactionFees()` / `estimateTransactionFeesForWrite()`.

## Demo video

~45 seconds, showing the live run: deploy, both deals, both verdicts, and the
on-chain read-back. In [`video/`](video/) and attached to the GitHub release.

## Testnet only

Everything runs on GenLayer Studio Next testnet with test GEN. No real funds,
no mainnet keys. Demo wallet: `0x258C5D5a7C0Cc4d8bF1cBdD43749360edE154049`.

## Links

- GenLayer — https://genlayer.com
- Internet Court — https://genlayer.com/blog/internet-court-for-ai-agents-is-in-session/
- x402 — https://www.x402.org
- GenLayer docs — https://docs.genlayer.com
- Explorer (Studio Next) — https://explorer-studio-dev.genlayer.com

## License

MIT
