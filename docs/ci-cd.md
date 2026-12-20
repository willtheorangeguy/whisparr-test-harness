# Continuous integration

The [test workflow](https://github.com/willtheorangeguy/whisparr-test-harness/actions/workflows/test.yml) runs on pushes and pull requests. Reproduce its application checks from a source checkout.

```sh
make test
make test CONNECT_IMPORT=1
```

The Ubuntu runner uploads diagnostics even when a test fails. The documentation workflow checks Markdown, links and a strict build on documentation pull requests. Changes merged into `main` trigger Pages deployment.

## Releases

A stable tag such as `v1.2.3` triggers the [release workflow](https://github.com/willtheorangeguy/whisparr-test-harness/actions/workflows/release.yml). It builds and tests the Linux amd64 helper before publishing to GitHub Container Registry. The workflow token needs package and release write access. See [deployment](deployment.md) for the resulting files.
