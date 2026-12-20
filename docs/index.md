# Whisparr Test Harness

Export a synthetic scene inventory from Whisparr Eros using an isolated Docker project.

## Key features

- Exercise Whisparr 3.6.5.1886 against one fictional scene with an audiovisual test pattern.
- Run your own adapter with the same disposable credentials and fixture manifest.
- Inspect the result after Docker removes the test volumes.

## Quick start

Use Python 3.12 and Docker with Linux containers and the Compose v2 command interface. From a [checkout or extracted release](installation.md), run the baseline.

```sh
python harness.py test
```

The extension writes `inventory.json` with the scene ID, type `scene` and video basename.

## Where to next

- [Follow the first run](getting-started.md) to locate the result.
- [Replace the reference extension](api.md) to test your integration.
- [Investigate a failure](troubleshooting.md) before resetting the project.

## Support

[File an issue](https://github.com/willtheorangeguy/whisparr-test-harness/issues/new) with the runtime version and a redacted error.
