# Run Recovery Ledger

Review a failed automation run without accidentally repeating an email, publication, payment, or data write.

## Run

Use Python 3.10 or later. Projects that use named time zones require the system IANA time-zone database or the optional Python tzdata package. From this project directory, run:

```sh
python3 scripts/run.py example.json
python3 check.py
```

Copy `example.json` and replace its values with your own. The tool prints JSON to standard output. Malformed input exits with status 2 and a message on standard error. All provided examples are synthetic.

## Input and output

Give a nonempty ordered `steps` list. Each step has unique `id`, `status` (done, failed, unknown, or pending), `effect` (read or write), `receipt` (string or null) and `idempotent` (boolean). For writes, use a verified nonempty receipt and a verified idempotency guarantee where applicable. The ledger advises retry, investigate, reconcile, or skip. After an unresolved step, later unfinished steps stay blocked by default. This is a dry analysis and never executes a retry.

## Use in Claude

Upload the individual skill ZIP in Claude under Customize → Skills. Enable the skill and ask it to perform the workflow described in SKILL.md. Running the bundled script requires a Claude environment with code execution.

Original implementation for Kinshu.ai. Runtime uses the Python standard library. The data and files stay local when the command is run locally.

## Example result

Run `python3 scripts/run.py example.json` from the repository root. The included sample produces this output.

```json
{
  "steps": [
    {
      "id": "read-source",
      "action": "skip"
    },
    {
      "id": "send-client-email",
      "action": "reconcile"
    },
    {
      "id": "write-log",
      "action": "blocked",
      "blocked_by": "send-client-email"
    }
  ]
}
```

[Report a problem or propose a change](CONTRIBUTING.md)
