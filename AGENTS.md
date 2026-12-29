# Anki CLI agent guide

- This is the public code repository. Keep card contents, queue/ledger data, collection files, credentials, personal operating instructions and private history outside Git. Use synthetic fixtures for development.
- Use the official headless backend; do not add automatic Desktop launch, AnkiConnect fallback, force-close behavior or automatic full-sync direction.
- Collection operations require the intended local profile and exclusive ownership. Enqueue records intent; it does not prove application or remote delivery. Read actual cards and the separate sync result before reporting an authorized operation complete.
- [pyproject.toml](pyproject.toml) and [uv.lock](uv.lock) own packaging and pinned dependencies; [src/anki_cli](src/anki_cli) owns behavior and [tests](tests) contains isolated fixtures. Documentation work does not require opening a collection, draining jobs or syncing an account.
- Personal study conventions and agent approval policies belong to the invoking workflow, not this public package. Preserve the requested scope when using search, clear, move or telemetry commands.

## Memory map

- [README](README.md) covers installation and first use. Keep its English body under 300 characters.
- [Operations](docs/operations.md) covers collection ownership, queue recovery and verification. The [headless queue decision](docs/decisions/2026-10-01-headless-local-queue.md) explains the design.
- Check [STATE.md](STATE.md) for active handoffs and temporary blockers when resuming work. [GitHub Issues](https://github.com/JiehoonKwak/anki-cli/issues) tracks deferred CLI work.
