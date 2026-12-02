# Contributing to Plot4GMNS

Contributions to code, tests, documentation, tutorials, and validation with
GMNS networks and demand data are welcome.

Follow the [Plot4GMNS Code of Conduct](CODE_OF_CONDUCT.md). Report suspected
security vulnerabilities through the private channel in the
[security policy](SECURITY.md).

## Report a problem or request support

Contact [Plot4GMNS maintainer Xiangyong Luo](mailto:luoxiangyong01@gmail.com)
with bug reports, feature requests, documentation suggestions, or usage
questions.

For a bug report, include your operating system, Python and Plot4GMNS versions,
and how you installed Plot4GMNS. Identify the plotting function and arguments,
the expected and observed output, and any traceback. For data-related issues,
name the relevant CSV files and columns, units, and coordinate convention.
Use a small GMNS example you have permission to share, with private details
removed.

For larger changes, discuss the intended behavior and scope with the
maintainer before opening a pull request. Installation testing, dataset
validation, issue investigation, tutorials, and pull request reviews are also
welcome.

## Set up a development environment

Use Python 3.10 or later. Fork the repository, clone your fork, and create a
virtual environment from the repository root.

```text
python -m venv .venv
```

Activate the environment for your shell.

```powershell
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
```

```bash
# Linux or macOS
source .venv/bin/activate
```

Install the checkout in editable mode with pytest.

```text
python -m pip install -e . pytest
```

Use the prepared Tempe CSVs to try the plotting workflow. Follow the
[Plot4GMNS quickstart](README.md#beginner-quick-start) to run the example, the
[data preparation guide](tutorial/how_to_prepare_plot4gmns_accepted_data.md)
to create inputs, and the [documentation build guide](docs/source/README.md)
to preview edits to Read the Docs.

## Validate and submit a change

Keep changes focused. Preserve public APIs and output schemas unless an agreed
change requires otherwise. Describe inputs, outputs, units, and coordinate
conventions clearly. Add a regression test for a bug fix when practical and
update the relevant documentation and [changelog](CHANGELOG.md) when behavior
changes.

Run the relevant tests, followed by the existing suite when practical.

```text
python -m pytest -q
git diff --check
```

Open a pull request against `main`. Describe the change and its purpose,
include any related report or discussion, list the checks performed, and note
any verification gaps. The maintainers review proposed changes and may
request revisions.

If generative AI assisted your contribution, identify the tool and the affected
code or text in the pull request, and describe how you verified it. Contributors
remain responsible for correctness, licensing, and the evidence behind their
claims.
