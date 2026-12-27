# swerve-drive-analysis

The swerve drive systems FRC team 9106 could buy, compared from vendors' data and a physics model,
in a report built by Sphinx.

Vendors' performance data, such as spec-sheet numbers and motor curves, is committed with its
source and the date it was read. Their pictures are not: each picture's URL is committed, and a
script fetches it into `media/`, which git ignores, when the report is built.

## Getting set up

You need `uv` and `ninja`; on a Mac, `brew install uv ninja`.

```sh
uv sync                  # the environment, from uv.lock
uv run prek install      # the hooks that run before each commit
ninja check              # ruff, ruff format, mypy, the fast tests and the report
```

The report is built into `docs/_build/html/`; open its `index.html`.
