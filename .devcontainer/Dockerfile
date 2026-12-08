# https://github.com/microsoft/vscode-dev-containers/blob/main/containers/python-3/README.md
ARG VARIANT=3.13-bookworm
FROM mcr.microsoft.com/vscode/devcontainers/python:${VARIANT}
  && python3 -m pip install --no-cache-dir -r /tmp/pip-tmp/requirements.txt \
  && pipx install pre-commit ruff
