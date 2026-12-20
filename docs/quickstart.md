# Quick start

From the extracted [release](https://github.com/willtheorangeguy/whisparr-test-harness/releases/tag/v1.0.0), use the following command. Use Python 3.12 and Docker with Linux containers and the Compose v2 command interface.

```sh
python harness.py test
```

Exit code zero means the assertions passed. The extension writes `inventory.json` with the scene ID, type `scene` and video basename. [Read the report](testing.md) for the assigned identifiers.
