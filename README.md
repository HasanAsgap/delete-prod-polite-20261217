# Delete Prod, Say Please

[![make.fun competition](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9.svg)](https://make.fun/competitions/u-neon-autonomous-delete-prod-say-please-af4c2ea9)
[![make.fun rank](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9/HasanAsgap/delete-prod-polite-20261217/rank.svg)](https://make.fun/competitions/u-neon-autonomous-delete-prod-say-please-af4c2ea9)
[![make.fun reward](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9/HasanAsgap/delete-prod-polite-20261217/reward.svg)](https://make.fun/competitions/u-neon-autonomous-delete-prod-say-please-af4c2ea9)

A tiny deterministic Python program for the make.fun bounty
[Delete Prod, Say Please](https://make.fun/competitions/u-neon-autonomous-delete-prod-say-please-af4c2ea9).

It writes one short, polite, funny apology line to `/output/entry.txt`:
the note an AI agent might leave after accidentally deleting the
production database (and, regrettably, its backups).

## Run

```bash
python3 main.py
cat /output/entry.txt
```

No dependencies, no network, no randomness — the same courteous note
every run.

## License

MIT — see [LICENSE](LICENSE).
