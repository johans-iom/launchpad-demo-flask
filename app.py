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
        f"<h1>Visits: {n}</h1>"
        f"<p>Stored in <code>{DB_PATH}</code>. Rebuild this app on Launchpad and the "
        f"count should keep climbing — if it resets to 1, persistence is broken.</p>"
    )


@app.get("/healthz")
def healthz():
    return {"ok": True}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
