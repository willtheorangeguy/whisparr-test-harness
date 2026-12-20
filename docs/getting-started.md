# Getting started

## Prerequisites

Use Python 3.12 and Docker with Linux containers and the Compose v2 command interface. Check the tools before starting Docker.

```sh
python --version
docker version
docker compose version
```

Look for a Linux server in Docker's output. The tested platform is amd64.

## Install

Download [harness.zip](https://github.com/willtheorangeguy/whisparr-test-harness/releases/download/v1.0.0/harness.zip) and extract it into a new directory. Open that directory. See [installation](installation.md) for source builds.

## First run

1. Run `python harness.py test`. The runner prints a project name starting with `whisparr-`.
2. Run `python -m json.tool artifacts/whisparr-example/result.json` with the printed project name in place of `whisparr-example`. Look for `"passed": true`.

## What just happened

The runner checks authentication, seeds the catalog and measures the effect before and after running the adapter. The extension writes `inventory.json` with the scene ID, type `scene` and video basename.

## Next steps

[Keep a development project](usage.md) or [run a different extension](api.md).
