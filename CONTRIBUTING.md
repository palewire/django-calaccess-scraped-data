# Contributing

Clone the repository, move into the directory, and prepare the checkout.

```sh
make bootstrap
```

It works in the main checkout or a linked worktree, and installs the locked
dependencies with [uv](https://docs.astral.sh/uv/).

Install pre-commit to run quick automatic fixes against your work.

```sh
uv run pre-commit install
```

Run the fast, non-mutating checks (lint, format, types, dependencies, workflows).

```sh
make check
```

Run the full local suite before opening a pull request. It adds the tests and a
package build.

```sh
make verify
```

The tests need no network. By default they run against an in-memory
SQLite database and read the saved HTML and CSV files that ship in the package.
Nothing in the test suite calls the California Secretary of State website, so
there are no `live` tests. The scrapers read the saved HTML in
`calaccess_scraped/html/`. Only the proposition committee scraper opens a
browser (Selenium and Firefox) to download a page that is not saved yet.

This package stays on Django 4.0 and Python 3.9 or newer (tested on 3.9 to
3.12). CI runs the tests on each of those Python versions. To run one locally:

```sh
make test UV_PYTHON=3.10
```

To run against PostgreSQL instead of SQLite, set
`CALACCESS_TEST_DATABASE=postgresql` and install the `example` group.

## The example project

`example/` is a small Django project for trying the app in a browser. Run it
with `make runserver` or `make shell`. It expects a local PostgreSQL database
(see `example/project/settings_postgresql.py.template`) and installs
`psycopg2-binary` from the `example` dependency group.

## Releasing

A maintainer sets the version in `pyproject.toml`, tags the release, then runs
`make ship` from a clean checkout with PyPI credentials to build and upload it. Agents must not tag or publish.
