# Architecture

## Overview

The host controls the disposable project. The runner handles setup while the extension works through the real server.

```mermaid
flowchart LR
    Host -->|starts| Compose
    Compose -->|runs| Runner
    Compose -->|runs| Extension
    Runner -->|seeds while stopped| Catalog
    Server -->|reads| Catalog
    Runner -->|verifies| Server
    Extension -->|queries| Server
```

## Components

### Host

`harness.py` selects a project and controls Compose. No service needs the Docker socket.

### Runner

`catalog.py` writes records into the exact server's initialized SQLite schema after shutdown. This bypasses metadata lookup, refresh and ordinary add validation. Never attach an existing library or production config.

### Server and extension

Whisparr generates its own credentials. The adapter receives runtime identifiers through `/exchange/fixture.json`. Runtime networking is internal and no browser port is published.

## Data flow

The runner resolves profiles and creates a root folder. After restart it verifies one fictional scene with an audiovisual test pattern. The app links an eight-second FFmpeg clip with generated audio through a rescan. Library and staging share /data.

## Directory layout

```text
compose.yaml   Source service definitions
harness.py     Host lifecycle
probe.py       API and effect checks
reference.py   Reference adapter
artifacts/     Per-project diagnostics
```

Inspect a live development project with `python harness.py logs`.
