# Usage

Run commands from the checkout or extracted bundle. GNU Make exposes each action as a target, for example `make test`.

| Command | Result |
| --- | --- |
| `python harness.py up` | Start the app and verify authentication and Connect Test delivery. |
| `python harness.py seed` | Start or reuse development state and reconcile one fictional scene with an audiovisual test pattern. |
| `python harness.py logs` | Print filtered app logs for the selected project. |
| `python harness.py down` | Stop services and retain volumes. |
| `python harness.py reset` | Delete the selected project's disposable volumes. |
| `python harness.py test` | Run a separate baseline and clean up on exit. |

## Inspect the catalog

```sh
python harness.py seed
python harness.py logs
python harness.py down
```

The ignored `.state` file remembers the development project. Run `python harness.py seed` again to reuse its data. The default test creates a separate project even when development services are running.
