# Deployment

The published helper image supplies both the runner and extension. The server uses its own [image pin](configuration.md).

```sh
docker pull ghcr.io/willtheorangeguy/whisparr-test-harness:v1.0.0
```

Download [the bundle](https://github.com/willtheorangeguy/whisparr-test-harness/releases/tag/v1.0.0) to get the host scripts. In the extracted directory, validate service definitions and run the packaged test.

```sh
docker compose --profile integration config -q
python harness.py test
```

The release Compose file pins the helper digest. No registry login is required for the public image. Keep each version in a separate directory.
