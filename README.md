# python-boilerplate

[![CI](https://github.com/alexferl/python-boilerplate/actions/workflows/test.yaml/badge.svg)](https://github.com/alexferl/python-boilerplate/actions/workflows/test.yaml)
[![Coverage Status](https://coveralls.io/repos/github/alexferl/python-boilerplate/badge.svg?branch=master)](https://coveralls.io/github/alexferl/python-boilerplate?branch=master)

A minimalistic, batteries-included Python boilerplate.

Includes:

- [coverage](https://coverage.readthedocs.io) with test coverage uploaded to [Coveralls](https://coveralls.io)
- [mypy](https://mypy-lang.org) static type checker
- [pre-commit](https://pre-commit.com) hooks
- [ruff](https://docs.astral.sh/ruff/) linting and formatting
- [CodeQL](https://codeql.github.com) analysis
- Multi-stage [Dockerfile](Dockerfile) with a non-root user

## Requirements

- Python 3.14+
- [uv](https://docs.astral.sh/uv/)
- Docker (optional, for building images)

## Using

```shell
git clone https://github.com/alexferl/python-boilerplate.git myapp
cd myapp
make dev
```

See which other commands are available with:

```shell
make help
```

## CI

| Workflow | Description |
| --- | --- |
| `lint` | Runs `ruff` and `mypy` |
| `test` | Runs tests on Python 3.14 and 3.15 with coverage |
| `pre-commit` | Runs all pre-commit hooks |
| `codeql` | Static security analysis |

## License

[MIT](LICENSE)
