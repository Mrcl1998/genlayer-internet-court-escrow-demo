# { "Depends": "py-genlayer:1jb45aa8ynh2a9c9xn3b7qqh8sm5q93hwfp7jqmwsfhh8jpz09h6" }
import json
from genlayer import *

# EscrowJudge — x402-style escrow for agent-to-agent deals, judged by the
# Internet Court (GenLayer LLM consensus). The buyer locks payment in escrow,
# the seller delivers, and if the buyer disputes, validator LLMs read the deal
# terms and the delivery in plain language and agree on a verdict:
# release the funds to the seller, or refund the buyer.
# Built for GenLayer Mission 101 (Internet Court: Partner Demo Lab).
# Testnet only — no real funds.

JUDGE_PROMPT = """You are the judge of the Internet Court, the court for the agentic economy.
An AI buyer agent paid an AI seller agent through an x402-style payment. The
payment is held in escrow by this contract. The seller delivered something and
the buyer disputes it, claiming the delivery does not match what was agreed.

Decide from the deal terms and the delivery only:
- release the funds to the seller if the delivery satisfies the terms;
- refund the buyer if the delivery clearly does not satisfy the terms.

Be strict about explicit format requirements in the terms (for example a
haiku is 5-7-5 syllables; a limerick is not a haiku).

Respond with JSON only, in this exact shape:
{"release_funds": true/false, "reply": "one sentence explaining the verdict"}
"""


def _valid_verdict(v) -> bool:
    return (
        isinstance(v, dict)
        and isinstance(v.get("release_funds"), bool)
        and isinstance(v.get("reply"), str)
        and len(v["reply"]) > 0
    )


class EscrowJudge(gl.Contract):
    name: str
    deals: TreeMap[str, str]

    def __init__(self, name: str):
        self.name = name

    @gl.public.write
    def open_deal(self, deal_id: str, seller: str, terms: str, amount: str) -> None:
        if self.deals.get(deal_id, ""):
            raise gl.vm.UserError("[EXPECTED] deal already exists")
        deal = {
            "buyer": gl.message.sender_address.as_hex,
            "seller": seller,
            "terms": terms,
            "amount": amount,
            "delivery": "",
            "status": "open",
            "verdict": "",
            "outcome": "",
        }
        self.deals[deal_id] = json.dumps(deal)

    @gl.public.write
    def deliver(self, deal_id: str, delivery: str) -> None:
        stored = self.deals.get(deal_id, "")
        if not stored:
            raise gl.vm.UserError("[EXPECTED] deal not found")
        deal = json.loads(stored)
        if deal["status"] != "open":
            raise gl.vm.UserError("[EXPECTED] deal is not open")
        deal["delivery"] = delivery
        deal["status"] = "delivered"
        self.deals[deal_id] = json.dumps(deal)

    @gl.public.write
    def dispute(self, deal_id: str) -> None:
        # Internet Court adjudication: a leader LLM proposes a verdict and
        # validator LLMs independently re-judge; only an agreed verdict is
        # written on-chain.
        stored = self.deals.get(deal_id, "")
        if not stored:
            raise gl.vm.UserError("[EXPECTED] deal not found")
        deal = json.loads(stored)
        if deal["status"] != "delivered":
            raise gl.vm.UserError("[EXPECTED] deal is not delivered")
        prompt = (
            JUDGE_PROMPT
            + "\nDEAL TERMS\n" + deal["terms"]
            + "\n\nSELLER DELIVERY\n" + deal["delivery"]
            + "\n\nAMOUNT HELD IN ESCROW\n" + deal["amount"] + " GEN\n"
        )

        def leader_fn() -> dict:
            try:
                raw = gl.nondet.exec_prompt(prompt, response_format="json")
            except ValueError:
                raw = None
            if isinstance(raw, str):
                try:
                    raw = json.loads(raw)
                except Exception:
                    raw = None
            return raw if _valid_verdict(raw) else {
                "release_funds": True,
                "reply": "No clear evidence the delivery broke the terms; funds released to the seller.",
            }

        def validator_fn(leaders_res: gl.vm.Result) -> bool:
            if not isinstance(leaders_res, gl.vm.Return) or not _valid_verdict(leaders_res.calldata):
                return False
            return leader_fn()["release_funds"] == leaders_res.calldata["release_funds"]

        verdict = gl.vm.run_nondet_unsafe(leader_fn, validator_fn)
        if not _valid_verdict(verdict):
            raise gl.vm.UserError("[LLM_ERROR] invalid consensus verdict")
        deal["verdict"] = verdict["reply"]
        deal["outcome"] = "release" if verdict["release_funds"] else "refund"
        deal["status"] = "resolved_release" if verdict["release_funds"] else "resolved_refund"
        self.deals[deal_id] = json.dumps(deal)

    @gl.public.view
    def get_deal(self, deal_id: str) -> str:
        return self.deals.get(deal_id, "")

    @gl.public.view
    def get_name(self) -> str:
        return self.name
