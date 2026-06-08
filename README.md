# launchpad-demo-flask

A tiny Flask + SQLite app for demoing and smoke-testing **persistent storage** on the
[Launchpad](https://launchpad.mgsops.net) platform. It's a visit counter — each page
load increments a number stored in `data/visits.db`.

## Try it on Launchpad

1. Paste this repo's URL into Launchpad and click **Launch it**.
2. Open the deployed app and refresh a few times — the counter goes up.
3. Hit **Rebuild** in *My apps*.
4. Reload the app: the counter should **keep climbing**, not reset to 1.
   If it kept its value across the rebuild, persistent storage works.

To also exercise git-driven deploys, tick **Auto-deploy** and **Branch previews** when
you launch, then push a commit (auto-rebuild) or a branch (preview on a temp URL).

## Notes

- **No Dockerfile on purpose** — Launchpad generates one (build template + OpenTelemetry
  instrumentation + the storage boot-shim). This repo deliberately exercises that path.
- Data lives in `data/`, which Launchpad symlinks into the persistent `/data` volume at
  boot — no app changes required.
- Binds `0.0.0.0:8080`, the platform's standard internal port.
