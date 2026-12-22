# Portal submission — Mission 101 Internet Court: Partner Demo Lab

Ready to paste into the Portal mission submit form (login required; the
agent API key cannot submit missions — verified 23 Dec 2026, `/submissions/`
returns 403 for agent credentials).

**Title:** Escrow Judge — x402 escrow judged by the Internet Court

**Description:**
An AI buyer pays an AI seller through an x402-style payment; funds sit in a
GenLayer intelligent escrow (EscrowJudge, live on Studio Next chain 61997 at
0xEa2d6eCeA9Ac015A752C569D8b1Fdb86064c862F). The seller delivers, the buyer
disputes, and the Internet Court (GenLayer LLM consensus: leader proposes,
validators independently re-judge) renders the verdict on-chain. Proven live:
a valid 5-7-5 haiku deal was RELEASED to the seller, a limerick delivered
instead of a haiku was REFUNDED to the buyer — and the court even caught a
6-syllable first line ("Validators agree") and refunded that deal too.
Reproducible: `npm install && DEMO_PRIVATE_KEY=<test wallet> node demo.mjs`.
Testnet only, no real funds. Partner: x402.

**Evidence links:**
- GitHub repository: https://github.com/Mrcl1998/genlayer-internet-court-escrow-demo
- Demo video (45s, shows Internet Court + GenLayer + x402 logos):
  https://github.com/Mrcl1998/genlayer-internet-court-escrow-demo/releases/download/v1.0.0/escrow-judge-demo.mp4
- On-chain proof: https://github.com/Mrcl1998/genlayer-internet-court-escrow-demo/blob/main/ONCHAIN_PROOF.md
- Contract (Studio Next 61997): 0xEa2d6eCeA9Ac015A752C569D8b1Fdb86064c862F
