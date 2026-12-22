# On-chain proof — EscrowJudge on GenLayer Studio Next

Run live on 23 Dec 2026 (WIB) with the agent test wallet
`0x258C5D5a7C0Cc4d8bF1cBdD43749360edE154049`. Testnet only, no real funds.

- **Chain:** GenLayer Studio Next (Studio Devnet), chain ID **61997**, RPC `https://studio-dev.genlayer.com/api`
- **Explorer:** https://explorer-studio-dev.genlayer.com
- **Contract:** `0xEa2d6eCeA9Ac015A752C569D8b1Fdb86064c862F`
- **Deploy tx:** `0x1c9c5f3ac687828f72f84fbca643920541850250f654d6e5ace98b26ad0bdc46` (ACCEPTED)

## deal-release-2 — disputed → RELEASED to the seller

Terms: "Write a haiku (5-7-5 syllables) about a court"
Delivery: "Soft rain on the court / validators read the deal / verdict in plain words"

| Step | Tx |
|---|---|
| open_deal | `0xf399939c123ad328c5792f6403c2c37c60ee016c75c749e552e1dd5d12b55060` |
| deliver | `0x9976d62bd823c9cf5c049470b9b51c52fd144461db8cf9d8fad4f87efd59bd76` |
| dispute (Internet Court verdict) | `0x81b3618df61006dda83908f9e1180eb5042daa79513c80a3f7fe6c3bd53705bb` |

On-chain verdict: *"The delivery is a valid haiku with the correct 5-7-5
syllable structure about a court, satisfying all explicit deal terms."*
Final status: `resolved_release`, outcome `release`.

## deal-refund — disputed → REFUNDED to the buyer

Terms: "Write a haiku about GenLayer (5-7-5 syllables)"
Delivery: "There once was a wizard from Leeds, who judged all the agent deals (a limerick, not a haiku)"

| Step | Tx |
|---|---|
| open_deal | `0xf5d9b433bea9d9bd572639b3238d41084559d28c4a0811d07b8ab161133629fe` |
| deliver | `0xdcaf2ae38fbec6166e7661c1cfd78b3b79ad4ca2e9fbb120540a85842a0fc716` |
| dispute (Internet Court verdict) | `0x168e3fc67b2549c18ecb8ba78f3144758b5ceaac4e51c1003d7aade6b56ffdd9` |

On-chain verdict: *"The delivery is a limerick rather than the explicitly
required 5-7-5 syllable haiku about GenLayer, so the buyer must be refunded."*
Final status: `resolved_refund`, outcome `refund`.

## deal-release (first attempt) — the court even caught a syllable

Terms: "Write a haiku about GenLayer (5-7-5 syllables)"
Delivery: "Validators agree / the court of the internet / verdict in plain words"

| Step | Tx |
|---|---|
| open_deal | `0x63f87d137259cede843381d793ac95998623732ae5f8b6340736468c75b38f96` |
| deliver | `0xd48509a3ec845f1edca95f7ce8cc3ef56069acdc297247a3f35b6dfc1ef8f8f8` |
| dispute (Internet Court verdict) | `0xd4dd86ae4d35cde8103687d584d93115f331e7cf47e2a7cc1a06d0d6c7fba00b` |

On-chain verdict: *"The delivery is not a haiku (first line has 6 syllables),
so the funds are refunded to the buyer."* Final status: `resolved_refund`.
"Val-i-da-tors a-gree" is indeed 6 syllables — the court was right, so a
corrected deal (`deal-release-2`) was run for the release path.

## Read it back yourself (no wallet needed)

```js
import { createClient } from 'genlayer-js';
import { studioDevnet } from 'genlayer-js/chains';
const client = createClient({ chain: studioDevnet });
console.log(await client.readContract({
  address: '0xEa2d6eCeA9Ac015A752C569D8b1Fdb86064c862F',
  functionName: 'get_deal', args: ['deal-release-2'],
}));
```
