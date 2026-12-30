# Documents

This folder holds documents about the repository tools. The playbook itself is in [playbook/](../playbook/README.md).
Edit this index by hand. Add one line each time you add a file.

| File | What it is for |
| --- | --- |
| [controls-adoption.md](./controls-adoption.md) | How the pinned controls were adopted, the receipt and the rollback. |
| [prit.md](./prit.md) | The `/prit` skill: commit check, push, PR, merge and cleanup in five scripts. |
| [ralph-looper.md](./ralph-looper.md) | How agents run a plan with the `ralph-looper` tool. |
| [routing.md](./routing.md) | Which executor does which kind of work. |
| [shortcuts.md](./shortcuts.md) | How to record and report deliberate shortcuts. |

## Repository tooling & acknowledgements

This repository uses the layout of [repo-template](https://github.com/dullroar/repo-template). Rules for AI agents are in [AGENTS.md](../AGENTS.md).

```bash
python3 scripts/build_indexes.py   # rebuild the generated indexes
python3 scripts/check_context.py   # run the context checks
```

See [Local and hosted verification](../AGENTS.md#local-and-hosted-verification) for the complete gate.

Some ideas in the repository layout were taken from [Ponytail](https://github.com/DietrichGebert/ponytail) with great gratitude.
