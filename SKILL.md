---
name: kinshu-run-recovery-ledger
description: "Review failed workflow runs and identify which steps need reconciliation before retries. Use for email, publishing, payments or data-writing workflows."
---

# Run Recovery Ledger

1. Collect the ordered steps, recorded status and verified receipts from the operator. Ask for identifiers and short status descriptions only. Leave credentials and customer data out of the input.
2. Mark idempotent true only when the same operation and stable key can be replayed safely with verified provider guarantees. Mark a timed-out write as unknown unless the provider confirms its outcome.
3. Use example.json and run `python3 scripts/run.py input.json`. For a reconcile result, identify the provider record or ledger the operator should verify before replaying.
4. Return the recovery sequence and blocked steps to the operator. Keep external retries and other effects outside this review.
