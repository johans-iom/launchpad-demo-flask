"""Launchpad demo: a Flask + SQLite visit counter.

Purpose-built to demo and smoke-test persistent storage on the Launchpad
platform. Each page load increments a counter stored in data/visits.db, so
after a Rebuild the number must keep climbing rather than resetting to 1.

There is deliberately NO Dockerfile — Launchpad generates one (build template
+ OpenTelemetry instrumentation + the persistent-storage boot shim). The shim
symlinks the data/ directory into the persistent /data volume at boot, so no
app changes are needed to get persistence.
"""
import os
import sqlite3

from flask import Flask

app = Flask(__name__)

DATA_DIR = "data"
DB_PATH = os.path.join(DATA_DIR, "visits.db")


def _db():
    os.makedirs(DATA_DIR, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.execute("CREATE TABLE IF NOT EXISTS counter (n INTEGER NOT NULL)")
    if conn.execute("SELECT 1 FROM counter").fetchone() is None:
        conn.execute("INSERT INTO counter (n) VALUES (0)")
        conn.commit()
    return conn


@app.get("/")
def home():
    conn = _db()
    conn.execute("UPDATE counter SET n = n + 1")
    conn.commit()
    n = conn.execute("SELECT n FROM counter").fetchone()[0]
    conn.close()
    return (
        "<div style='font-family:system-ui;max-width:42rem;margin:3rem auto;text-align:center'>"
        "<div style='background:#16a34a;color:#fff;padding:1rem;border-radius:.6rem;"
        "font-weight:700;font-size:1.25rem'>🚀 Auto-deploy works! — build v2 (pushed 2026-06-08)</div>"
        f"<h1 style='font-size:3.5rem;margin:1.5rem 0'>👀 Visits: {n}</h1>"
        f"<p>Stored in <code>{DB_PATH}</code>. Rebuild this app on Launchpad and the "
        f"count should keep climbing — if it resets to 1, persistence is broken.</p>"
        "</div>"
    )


@app.get("/healthz")
def healthz():
    return {"ok": True}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
