# Torii: GitLab-Primary Example

A tiny Python application used to demonstrate a reviewed public-subset
release. The application needs Python 3.10 or later and no extra packages.

## Quickstart

```bash
python3 -m src.hello
python3 -m src.hello Torii
python3 -m unittest discover -s tests -v
```

Expected greetings:

```text
Hello, world!
Hello, Torii!
```

Python callers can use:

```python
from src.hello import greet

print(greet("Reviewer"))
```

See [docs/usage.md](docs/usage.md) for the command examples.

## About The Review History

The initial commit is bootstrap scaffolding, not evidence of a completed
Torii publication. Subsequent release pull requests carry the actual proposed
snapshot, review and merge history. Creating a pull request does not merge it.


