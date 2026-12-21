# Project Layout and the Inventory Service

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Navigate the Inventory Service starting point and reference solution folders

## Prerequisites

[Interactive Docs: Swagger UI and ReDoc](../interactive-docs/README.md), with the environment active and the terminal in the repository folder.

## Concepts

The Inventory Service is the project that grows with this guide: an API for a fictional warehouse. Its folder has two kinds of code.

The app folder holds the current service, with its data in the data folder. The steps folder holds the practice of each module: start is where you write, and solution is the reference to compare with. Every module that has practice gets its own pair of folders.

Work in start, try on your own, and open solution only after your attempt. If you want a clean start again, Git can restore the original file.

## Examples

The parts that matter now:

```text
inventory-service/
  app/main.py
  data/inventory.json
  steps/
    m00/
      start/main.py
      solution/main.py
      solution/asgi_hello.py
      solution/buggy.py
      solution/call_service.py
```

Run the current service, which has its own command line and always listens on 127.0.0.1:

```bash
python inventory-service/app/main.py --port 8000
```

Check it from a second terminal (curl.exe on Windows):

```bash
curl http://127.0.0.1:8000/health
```

## Expected results

The answer is `{"status":"ok","serviceVersion":"0.1.0"}`. It has one field more than your M00 application, because the service in app is ahead of the M00 exercise.

## Common errors

No such file or directory: the terminal is not in the repository folder, so go back to the folder that contains inventory-service. Confusing the two applications: main.py exists in app, start and solution, so check which one your command names. Editing solution by accident: use git status to see what changed.

## Safety

All products and names in the dataset are fictional. Never put real customer data or passwords in a practice project, because it can end up in a public repository.

## Guided activity

Open the three main.py files and list one thing that app has and solution does not. Then change a line in start, run git status and git diff, and use git restore with the path of the file to undo it. Restore only what you do not want to keep.

## Summary

The app folder is the service, start is your workspace, and solution is the reference for each module.

## Navigation

[Guide](../../../README.md) · [Previous: Interactive Docs: Swagger UI and ReDoc](../interactive-docs/README.md) · [Next: Auto-reload, Logs and Debugging](../reload-and-debugging/README.md)
