# [Containerization] Writing a Dockerfile: Build a Small, Secure Image

A minimal Flask + Gunicorn API packaged across iterative Dockerfiles to compare image sizes, enforce non-root execution (`uid 10001`), and keep build contexts clean with `.dockerignore`.

## Image Size Progression

| Tag | Strategy | Size | Notes |
| :--- | :--- | :--- | :--- |
| `secure-img:v1` | Single-stage `python:3.12`, root user | `1.62GB` | Baseline (full Debian/Python image) |
| `secure-img:v2` | Single-stage `python:3.12-slim`, non-root `appuser` (`10001`) | `186MB` | ~88.5% smaller than `v1` |
| `secure-img:final` | Multi-stage wheel build + `python:3.12-slim`, non-root `10001`, `HEALTHCHECK` | `188MB` | +2MB over `v2` due to separate `/wheels` copy layer & healthcheck metadata |

## Key Decisions

* **`.dockerignore`:** Excludes `.git`, `.env`, caches, docs, and screenshots so build contexts stay small and secrets aren't sent to the daemon.
* **Multi-Stage Wheel Build:** Demonstrates wheel staging (`--wheel-dir /wheels` and offline install), though for pure-Python packages without native compilation `Dockerfile.v2` is slightly smaller (`186MB`).
* **Non-Root User (`10001:10001`):** Limits blast radius if the application process is compromised; app files are copied with `--chown=appuser:appuser`.
* **Runtime `HEALTHCHECK`:** Uses Python's standard library to hit `/healthz` without adding `curl` to the image.

## Quick Start (One Command)

```bash
docker build -t secure-img:final . && docker run --rm -p 8000:8000 --name secure-demo secure-img:final
```

## Verification & Break-and-Fix

* **Size comparison:** `screenshots/01-size-comparison.png`
* **Non-root & healthcheck:** `screenshots/02-nonroot-runtime.png`
* **Break-and-fix demo:** `screenshots/03-break-and-fix.png`
# dockerfile-secure-image_Glynac
