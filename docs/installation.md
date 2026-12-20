<!-- markdownlint-disable-file MD046 -->
# Installation

## Requirements

Use Python 3.12 and Docker with Linux containers and the Compose v2 command interface. The tested combination uses Linux amd64 containers, Python 3.12 and Docker Compose 5.6.1. GNU Make is optional. Allow registry access during setup.

## Choose a distribution

=== "Release"

    Download [harness.zip](https://github.com/willtheorangeguy/whisparr-test-harness/releases/download/v1.0.0/harness.zip) and extract it into an empty directory. The bundled `docker-compose.yml` uses a published helper image. The standalone YAML file only defines services.

=== "Source"

    ```sh
    git clone https://github.com/willtheorangeguy/whisparr-test-harness.git
    cd whisparr-test-harness
    ```

    The source checkout uses `compose.yaml` and builds the runner and extension locally.

## Verify the installation

```sh
python harness.py up
python harness.py reset
```

The first command prints Whisparr 3.6.5.1886 after authenticated startup. The second removes the development project.

## Upgrading

Reset disposable state with the previous version before switching images. Extract each release separately so a checkout's Compose file cannot override the release definition.

## Uninstalling

Run `python harness.py reset` in the project directory before deleting it. Retained tests need their own [project names](configuration.md).
