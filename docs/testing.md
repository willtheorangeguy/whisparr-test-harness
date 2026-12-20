# Testing

## Baseline

```sh
python harness.py test
```

The runner checks valid and invalid credentials, compares two seed manifests, requires the effect to be absent before starting the extension and then checks the positive result. The extension writes `inventory.json` with the scene ID, type `scene` and video basename.

## Connect events

Connect Test delivers eventType and instanceName plus movie, release, remoteMovie and applicationUrl.
Run `make test CONNECT_IMPORT=1` for a real ManualImport from /data/staging.
The short clip can be classified as a sample during automatic evaluation, so this
uses explicit manual selection. The receiver checks one Download event during the command
and verifies movie identity. Other fields include movieFile and remoteMovie, isUpgrade, release and customFormatInfo.

## Diagnostics

Read `artifacts/<project>/result.json` for runtime, image and fixture data. The current source also writes `junit.xml`. Filtered container logs appear in `docker.log`. Review them before posting publicly.
