# Python, Virtual Environments and Pinned Dependencies

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Create a virtual environment and install the pinned stack from the hashed lock

## Prerequisites

[What FastAPI Is](../what-is-fastapi/README.md), Git, and Python 3.12. The lock is generated for Python 3.11 and later; this repository tests it with 3.12.

## Concepts

A virtual environment is a folder with its own Python packages. It keeps the packages of this guide away from the ones your system or other projects use.

The file requirements/runtime.in names what the guide asks for: exact versions of FastAPI, Uvicorn and the other libraries of the lessons. The file requirements/runtime.txt is the lock: it lists every package that gets installed, including indirect ones, with an exact version and SHA-256 hashes.

With hash checking on, pip refuses a file whose content does not match the lock. You get the same packages that the guide was tested with, not whatever is newest today.

## Examples

Get the repository, then create and activate the environment on macOS or Linux:

```bash
git clone https://github.com/RamonRDR/fastapi-study-guide.git
cd fastapi-study-guide
python3 -m venv .venv
source .venv/bin/activate
```

The same steps in Windows PowerShell:

```powershell
git clone https://github.com/RamonRDR/fastapi-study-guide.git
cd fastapi-study-guide
python -m venv .venv
.venv\Scripts\Activate.ps1
```

With the environment active, the remaining commands are the same on every system:

```bash
python -m pip install --require-hashes --only-binary :all: -r requirements/runtime.txt
python -c "import fastapi; print(fastapi.__version__)"
```

## Expected results

The install ends with a line that starts with Successfully installed and lists 34 packages. The last command prints 0.168.4. While the environment is active, most terminals show (.venv) before the prompt.

## Common errors

ModuleNotFoundError for fastapi: the environment is not active in this terminal, so activate it again. PowerShell refuses to run Activate.ps1: skip activation and call .venv/Scripts/python.exe directly instead of python. An error about hashes: do not remove the option; check that you are using the lock from this repository. No matching distribution: your Python version or platform may have no prebuilt package, so check that python --version shows 3.12.

## Safety

Hashes protect you from a file that was swapped after the lock was made. They do not prove that a package is free of bugs or malicious code, so install only what you decided to trust. The .venv folder stays out of Git.

## Guided activity

Activate the environment and run python -m pip list. Find FastAPI, Starlette and Pydantic, and compare their versions with requirements/runtime.txt. Which two of the three are missing from requirements/runtime.in, and why are they installed anyway?

## Summary

Create a virtual environment, activate it, and install the lock with hash checking to work with the same versions as the guide.

## Navigation

[Guide](../../../README.md) · [Previous: What FastAPI Is](../what-is-fastapi/README.md) · [Next: ASGI and the Uvicorn Server](../asgi-and-uvicorn/README.md)
