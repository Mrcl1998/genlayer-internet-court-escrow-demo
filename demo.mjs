// End-to-end demo: deploy EscrowJudge to GenLayer Studio Next (chain 61997),
// run two agent-to-agent deals (one released, one refunded by the Internet
// Court), and print every tx hash. Testnet only — never use a mainnet key.
//
// Usage:
//   npm install
//   DEMO_PRIVATE_KEY=0x<studionet test wallet> node demo.mjs
import fs from 'node:fs';
import { createClient, createAccount } from 'genlayer-js';
import { studioDevnet } from 'genlayer-js/chains';

if (!process.env.DEMO_PRIVATE_KEY) {
  console.error('Set DEMO_PRIVATE_KEY to a Studio Next test wallet (test GEN only).');
  process.exit(1);
}
const account = createAccount(process.env.DEMO_PRIVATE_KEY);
const client = createClient({ chain: studioDevnet, account });
const code = fs.readFileSync(new URL('./contracts/escrow_judge.py', import.meta.url), 'utf8');

const deployEst = await client.estimateTransactionFees();
const deployTx = await client.deployContract({
  account, code, args: ['EscrowJudge'],
  fees: { distribution: deployEst.distribution, feeValue: deployEst.feeValue, messageAllocations: deployEst.messageAllocations },
});
console.log('deploy tx', deployTx);
const receipt = await client.waitForTransactionReceipt({ hash: deployTx, waitUntil: 'decided', interval: 5000, retries: 120 });
const address = receipt.recipient;
console.log('contract', address, receipt.statusName);

async function deal(id, terms, delivery) {
  for (const [fn, args] of [
    ['open_deal', [id, 'seller-agent', terms, '10']],
    ['deliver', [id, delivery]],
    ['dispute', [id]],
  ]) {
    const est = await client.estimateTransactionFeesForWrite({ account, address, functionName: fn, args });
    const tx = await client.writeContract({
      account, address, functionName: fn, args, value: 0n,
      fees: { distribution: est.distribution, feeValue: est.feeValue, messageAllocations: est.messageAllocations },
    });
    await client.waitForTransactionReceipt({ hash: tx, waitUntil: 'decided', interval: 5000, retries: 120 });
    console.log(id, fn, tx);
  }
  console.log(id, 'final state:', await client.readContract({ address, functionName: 'get_deal', args: [id] }));
}

await deal('deal-release', 'Write a haiku (5-7-5 syllables) about a court',
  'Soft rain on the court / validators read the deal / verdict in plain words');
await deal('deal-refund', 'Write a haiku about GenLayer (5-7-5 syllables)',
  'There once was a wizard from Leeds, who judged all the agent deals (a limerick, not a haiku)');
