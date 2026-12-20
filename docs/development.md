# Development

Start from the [source checkout](installation.md). Keep test inputs synthetic and run the alternate adapter after changing the manifest.

```sh
python -m compileall -q .
make test EXTENSION_RUNNER=alternate.py
```

The alternate script checks the server identity before delegating to the reference. Add a separate assertion when changing the intended effect. The extension writes `inventory.json` with the scene ID, type `scene` and video basename.

## Upstream context

[Eros](https://github.com/Whisparr/Whisparr-Eros) and [Hotio](https://hotio.dev/containers/whisparr/).
All harness code is local. There is no sibling dependency or fake application.

## Documentation changes

Follow the [shared build instructions](https://github.com/willtheorangeguy/mkdocs/blob/main/ROLLOUT.md) to stage the theme and run `mkdocs build --strict`. Keep generated theme assets out of Git.
