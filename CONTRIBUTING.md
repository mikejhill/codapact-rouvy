# Contributing

Most of this repository is generated. Change the source, then regenerate:

| To change | Edit |
| --- | --- |
| Commands, README, or contract fixes | `codapact.yaml` |
| Operations, parameters, and results | `contracts/rouvy.yaml` |
| Requests and answers of the website | `handlers/site.py`, `handlers/turbo_stream.py` |
| Sign-in | `handlers/account.py` |

Never edit `gen/` or `README.md`.

```console
uv sync
uv run codapact generate
uv run pytest
```

Record a new answer from the site only to learn its shape. Never commit one: they hold
personal data and can repeat a password. Tests use invented answers (`tests/wire.py`).
When you have seen an operation work, remove its `x-observed: false`.

Do not add ways around ROUVY's bot check, such as imitating a browser.

Pull requests are squash-merged, so the title becomes the commit and drives the version:
use [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/). Merging the
release pull request tags the version and publishes it to PyPI.
