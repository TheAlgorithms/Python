# CI Notes — machine_learning/random_forest_classifier.py (R23-T045)

Before refactoring, pytest collects nothing testable from machine_learning/random_forest_classifier.py because there are 0 doctests and the logic only lives inside main().

- CI pytest command, --ignore list, coverage, and ruff rules: see .github/workflows/build.yml and pyproject.toml [tool.pytest].
- Baseline pytest result on unmodified file: 0 doctests collected/passed; only main() exists.
- DIRECTORY.md & scripts: checked without hand-editing DIRECTORY.md; validated via scripts/build_directory_md.py and scripts/validate_filenames.py.
