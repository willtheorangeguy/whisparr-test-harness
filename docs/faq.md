# FAQ

## Why is there no browser URL?

The runner reaches `http://app:6969/api/v3/` on an internal network. No host port is published.

## Why does a test ignore my seeded project?

`python harness.py test` chooses a fresh project. Use `python harness.py seed` for persistent development state.

## Does a Connect Test prove import delivery?

No. It checks delivery of a setup payload. Use the manual import scenario in [testing](testing.md) for a real Download event.

## Can I use production credentials?

Keep the generated key. The offline bootstrap modifies the project database and requires disposable volumes.
