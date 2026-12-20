<h1 align="center">Whisparr Test Harness</h1>
<h4 align="center">Export a synthetic scene inventory from Whisparr Eros using an isolated Docker project.</h4>

[![Issues](https://img.shields.io/github/issues/willtheorangeguy/whisparr-test-harness)](https://github.com/willtheorangeguy/whisparr-test-harness/issues)
[![Pull requests](https://img.shields.io/github/issues-pr/willtheorangeguy/whisparr-test-harness)](https://github.com/willtheorangeguy/whisparr-test-harness/pulls)
[![License](https://img.shields.io/github/license/willtheorangeguy/whisparr-test-harness)](LICENSE.md)
[![Release](https://img.shields.io/github/v/release/willtheorangeguy/whisparr-test-harness)](https://github.com/willtheorangeguy/whisparr-test-harness/releases)
[![test](https://github.com/willtheorangeguy/whisparr-test-harness/actions/workflows/test.yml/badge.svg)](https://github.com/willtheorangeguy/whisparr-test-harness/actions/workflows/test.yml)
[![release](https://github.com/willtheorangeguy/whisparr-test-harness/actions/workflows/release.yml/badge.svg)](https://github.com/willtheorangeguy/whisparr-test-harness/actions/workflows/release.yml)
[![docs](https://github.com/willtheorangeguy/whisparr-test-harness/actions/workflows/docs.yml/badge.svg)](https://github.com/willtheorangeguy/whisparr-test-harness/actions/workflows/docs.yml)
[![docs-lint](https://github.com/willtheorangeguy/whisparr-test-harness/actions/workflows/docs-lint.yml/badge.svg)](https://github.com/willtheorangeguy/whisparr-test-harness/actions/workflows/docs-lint.yml)

[Installation](#installation) · [Usage](#usage) · [Documentation](#documentation) · [Support](#support) · [Contributing](#contributing) · [License](#license)

## Key Features

- Run Whisparr 3.6.5.1886 on Linux amd64.
- Seed a fictional catalog with one fictional scene with an audiovisual test pattern.
- Export a synthetic scene inventory from Whisparr Eros.
- Check the effect before and after starting the extension.
- Collect test results and filtered logs in `artifacts/`.

## Installation

Use Python 3.12 and Docker with Linux containers and the Compose v2 command interface.

```sh
git clone https://github.com/willtheorangeguy/whisparr-test-harness.git
cd whisparr-test-harness
```

## Usage

```sh
python harness.py test
```

The extension writes `inventory.json` with the scene ID, type `scene` and video basename.

## Documentation

[Documentation site](https://williamvdg.me/whisparr-test-harness/) · [Installation](docs/installation.md) · [Usage](docs/usage.md) · [Configuration](docs/configuration.md) · [Troubleshooting](docs/troubleshooting.md)

## Support

Open a [GitHub Discussion](https://github.com/willtheorangeguy/whisparr-test-harness/discussions/new) or file an [issue](https://github.com/willtheorangeguy/whisparr-test-harness/issues/new/choose).

## Contributing
Contributions welcome. See the org-wide [Contributing Guide](https://github.com/willtheorangeguy/.github/blob/main/CONTRIBUTING.md) and [Code of Conduct](https://github.com/willtheorangeguy/.github/blob/main/CODE_OF_CONDUCT.md).

## License
MIT — see [`LICENSE.md`](LICENSE.md).
