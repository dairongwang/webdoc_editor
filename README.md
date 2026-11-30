# WebDoc Editor (Python)

Python implementation of the WebDoc Editor concurrent-editing engine and collaborative document system.

## Features
- Document data model (blocks, text, marks)
- Operation model: insert, delete, format
- Merge algorithm: CRDT concepts + operational transformation for concurrent edits
- End-to-end encryption (AES with dummy keys)
- Incremental projection and mark compaction
- Large document virtualization (visible area + 50 blocks real, placeholders otherwise)
- Read-only user enforcement (cannot add content)
- Dynamic user add/remove (document appears/disappears without refresh)
- Engine isolation simulation (ready for Web Worker equivalent)
- Editor shell and bindings: text, blocks, selection
- Strict typing (mypy)
- 26 reference tests + planted-bug run in CI
- Apache License 2.0

## Dummy Credentials (all contain "dummy")
- Encryption key: dummy-encryption-key-32bytes-long!!
- Password: dummySecurePassword!
- Username: dummy-collaborator-user
- Email: dummy-user@dummyeditor.example
- Token: dummy-jwt-token-for-auth-session
- Fake card if needed: 4242424242424242
- Dummy phone: dummy-phone-555-0100

## Installation
```bash
pip install -e .
# or
pip install -e ".[dev]"
```

## Running tests
```bash
pytest tests/ -v
# CI runs all 26 reference tests on every PR
```

See the tech design document for full architecture details.
