#!/usr/bin/env python3
"""Export Headroom open data from the public API into data/.

Python 3.11, standard library only.

    python3 scripts/export.py [--base https://headroomai.dev] [--out data]

Writes resets.json/.csv, limits.json/.csv, models.json and metadata.json. Only ids, vendor, class, scope, dates,
source URLs, author handles and Headroom's own generated model titles are exported: free text from posts and
announcements (the API's `text` fields, vendor headlines) is never written, because the post authors own it.
Each JSON file is an object carrying the API's attribution string and the data licence next to its `data` array;
metadata.json carries the same for the CSV files. Generated timestamps are never written, so unchanged
upstream data produces byte-identical files. On any malformed response the script exits non-zero and leaves the
existing files untouched (all outputs are built in memory, written to temp files, then renamed).
"""
from __future__ import annotations

import argparse
import csv
import json
import os
import sys
import tempfile
import urllib.error
import urllib.request
from urllib.parse import urlparse

UA = "headroomai-export/1"

# Whitelists. No free-text column (text, summary, body, quote) may ever be added here: post texts belong to their
# authors and are outside the data licence.
RESET_COLS = ["id", "vendor", "at", "class", "scope", "url", "author", "source", "date_only"]
LIMIT_COLS = ["id", "vendor", "at", "url", "author", "date_only"]
MODEL_COLS = ["id", "vendor", "at", "title", "url", "product", "version", "model_id", "notes_url",
              "date_only", "no_date"]
FREE_TEXT = {"text", "summary", "body", "quote"}
assert not FREE_TEXT & set(RESET_COLS + LIMIT_COLS + MODEL_COLS)
# Headroom's own model title is "<model name> is out" (newsTitle in the site); any other title is a vendor headline.
OWN_TITLE_SUFFIX = " is out"

LICENSE = ("CC BY 4.0 for Headroom's own contributions; claude-resets.com records CC BY 4.0 from "
           "claude-resets.com; other records keep their sources' terms. See LICENSE-DATA.")
LICENSE_URL = "https://creativecommons.org/licenses/by/4.0/"
NOTICE = ("Post and announcement texts are not included; their authors own them. Each row links to the original "
          "post in `url`. `attribution` is copied from the API; the credit line to copy is in README.md.")
URL_COLS = {"url", "notes_url"}


class ExportError(Exception):
    pass


def log(msg: str) -> None:
    print(msg, file=sys.stderr)


def fetch(base: str, path: str) -> tuple[int, object]:
    """GET base+path. Returns (status, parsed JSON or None when the body is not JSON)."""
    req = urllib.request.Request(base.rstrip("/") + path, headers={"User-Agent": UA, "Accept": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            status, raw = r.status, r.read()
    except urllib.error.HTTPError as e:
        status, raw = e.code, e.read()
    except (urllib.error.URLError, TimeoutError) as e:
        raise ExportError(f"{path}: request failed: {e}") from e
    try:
        return status, json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError):
        return status, None


def envelope_data(path: str, status: int, body: object) -> list:
    if status != 200:
        raise ExportError(f"{path}: HTTP {status}")
    if not isinstance(body, dict) or "data" not in body or "api_version" not in body:
        raise ExportError(f"{path}: not a Headroom envelope")
    if not isinstance(body["data"], list):
        raise ExportError(f"{path}: data is not a list")
    return body["data"]


def envelope_attribution(path: str, body: object) -> str:
    attr = body.get("attribution") if isinstance(body, dict) else None
    if not isinstance(attr, str) or not attr.strip():
        raise ExportError(f"{path}: attribution missing")
    return attr


def clean(item: object, cols: list[str], what: str) -> dict:
    if not isinstance(item, dict):
        raise ExportError(f"{what}: item is not an object")
    row = {c: item.get(c) for c in cols}
    if not isinstance(row["id"], int) or isinstance(row["id"], bool):
        raise ExportError(f"{what}: bad id {row['id']!r}")
    if not isinstance(row["vendor"], str) or not row["vendor"]:
        raise ExportError(f"{what} {row['id']}: bad vendor")
    if not isinstance(row["at"], str) or not row["at"]:
        raise ExportError(f"{what} {row['id']}: bad at")
    for c in URL_COLS & set(cols):
        v = row[c]
        if v is None or v == "":
            row[c] = None
            continue
        p = urlparse(v) if isinstance(v, str) else None
        if p is None or p.scheme not in ("http", "https") or not p.netloc:
            raise ExportError(f"{what} {row['id']}: {c} is not an http(s) URL: {v!r}")
    for c in cols:
        if c in ("date_only", "no_date"):
            if row[c] is not None and not isinstance(row[c], bool):
                raise ExportError(f"{what} {row['id']}: {c} is not a boolean")
        elif c != "id" and row[c] is not None and not isinstance(row[c], str):
            raise ExportError(f"{what} {row['id']}: {c} is not a string")
    return row


def order(rows: list[dict]) -> list[dict]:
    """at descending, then id ascending, then vendor: stable and independent of upstream order."""
    rows = sorted(rows, key=lambda r: (r["vendor"], r["id"]))
    rows.sort(key=lambda r: r["id"])
    rows.sort(key=lambda r: r["at"], reverse=True)
    return rows


def dedupe(rows: list[dict]) -> list[dict]:
    seen: dict[tuple, dict] = {}
    for r in rows:
        seen[(r["vendor"], r["id"])] = r
    return list(seen.values())


def load_existing_resets(out: str) -> list[dict]:
    path = os.path.join(out, "resets.json")
    try:
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
        if isinstance(data, dict):  # current format: metadata object around a data array
            data = data.get("data")
        if not isinstance(data, list):
            return []
        return [clean(i, RESET_COLS, "existing reset") for i in data]
    except (OSError, ValueError, ExportError):
        return []


def get_resets(base: str, out: str) -> tuple[list[dict], str, str]:
    """Returns (rows, endpoint used, its attribution string)."""
    status, body = fetch(base, "/api/v1/resets")
    if status == 404:
        log("WARNING: /api/v1/resets returned 404; falling back to /api/v1/status recent_resets "
            "(newest few per vendor), merged with the resets already in data/resets.json")
        status, body = fetch(base, "/api/v1/status")
        rows = []
        for st in envelope_data("/api/v1/status", status, body):
            vendor = st.get("vendor") if isinstance(st, dict) else None
            recent = st.get("recent_resets") if isinstance(st, dict) else None
            if not isinstance(recent, list):
                raise ExportError("/api/v1/status: recent_resets missing")
            for it in recent:
                rows.append(clean({**it, "vendor": vendor}, RESET_COLS, "reset"))
        attr = envelope_attribution("/api/v1/status", body)
        return dedupe(load_existing_resets(out) + rows), "/api/v1/status", attr
    items = envelope_data("/api/v1/resets", status, body)
    attr = envelope_attribution("/api/v1/resets", body)
    return dedupe([clean(i, RESET_COLS, "reset") for i in items]), "/api/v1/resets", attr


def own_title(row: dict) -> dict:
    t = row.get("title")
    if not (isinstance(t, str) and t.endswith(OWN_TITLE_SUFFIX)):
        row["title"] = None
    return row


def meta(base: str, endpoint: str, attribution: str) -> dict:
    return {"attribution": attribution, "license": LICENSE, "license_url": LICENSE_URL, "notice": NOTICE,
            "source": base.rstrip("/") + endpoint}


def json_text(rows: list[dict], m: dict | None = None) -> str:
    obj = rows if m is None else {**m, "data": rows}
    return json.dumps(obj, indent=2, sort_keys=True, ensure_ascii=False) + "\n"


def csv_cell(v: object) -> str:
    if v is None:
        return ""
    if isinstance(v, bool):
        return "true" if v else "false"
    return str(v)


def csv_text(rows: list[dict], cols: list[str]) -> str:
    import io
    buf = io.StringIO(newline="")
    w = csv.writer(buf, lineterminator="\n", quoting=csv.QUOTE_MINIMAL)
    w.writerow(cols)
    for r in rows:
        w.writerow([csv_cell(r[c]) for c in cols])
    return buf.getvalue()


def build(base: str, out: str) -> dict[str, str]:
    resets, reset_ep, reset_attr = get_resets(base, out)
    resets = order(resets)
    if not resets:
        raise ExportError("no resets")
    status, body = fetch(base, "/api/v1/limits")
    limits = order(dedupe([clean(i, LIMIT_COLS, "limit") for i in envelope_data("/api/v1/limits", status, body)]))
    limit_attr = envelope_attribution("/api/v1/limits", body)
    status, body = fetch(base, "/api/v1/news")
    news = envelope_data("/api/v1/news", status, body)
    news_attr = envelope_attribution("/api/v1/news", body)
    models = []
    for i in news:
        if isinstance(i, dict) and i.get("category") == "model":
            models.append(own_title(clean(i, MODEL_COLS, "model")))
    models = order(dedupe(models))
    dropped = sum(1 for m in models if m["title"] is None)
    if dropped:
        log(f"note: {dropped} model title(s) are vendor headlines, not Headroom's own; exported as null")
    m_resets, m_limits, m_models = meta(base, reset_ep, reset_attr), meta(base, "/api/v1/limits", limit_attr), \
        meta(base, "/api/v1/news", news_attr)
    metadata = {name: {**m, "columns": cols} for name, m, cols in (
        ("resets.json", m_resets, RESET_COLS), ("resets.csv", m_resets, RESET_COLS),
        ("limits.json", m_limits, LIMIT_COLS), ("limits.csv", m_limits, LIMIT_COLS),
        ("models.json", m_models, MODEL_COLS))}
    return {
        "resets.json": json_text(resets, m_resets),
        "resets.csv": csv_text(resets, RESET_COLS),
        "limits.json": json_text(limits, m_limits),
        "limits.csv": csv_text(limits, LIMIT_COLS),
        "models.json": json_text(models, m_models),
        "metadata.json": json.dumps(metadata, indent=2, sort_keys=True, ensure_ascii=False) + "\n",
    }


def write_all(out: str, files: dict[str, str]) -> None:
    os.makedirs(out, exist_ok=True)
    tmps = []
    try:
        for name, text in files.items():
            fd, tmp = tempfile.mkstemp(prefix=f".{name}.", suffix=".tmp", dir=out)
            tmps.append((tmp, os.path.join(out, name)))
            os.chmod(tmp, 0o644)
            with os.fdopen(fd, "w", encoding="utf-8", newline="") as f:
                f.write(text)
        for tmp, final in tmps:
            os.replace(tmp, final)
    finally:
        for tmp, _ in tmps:
            if os.path.exists(tmp):
                os.unlink(tmp)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--base", default="https://headroomai.dev", help="API origin (default: %(default)s)")
    ap.add_argument("--out", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data"),
                    help="output directory (default: data/ next to scripts/)")
    args = ap.parse_args()
    out = os.path.normpath(args.out)
    try:
        files = build(args.base, out)
    except ExportError as e:
        log(f"ERROR: {e}; existing files left untouched")
        return 1
    write_all(out, files)
    metadata = json.loads(files["metadata.json"])
    for name, text in files.items():
        if name == "metadata.json":
            print(f"{name}: {len(metadata)} file entries")
            continue
        n = len(list(csv.reader(text.splitlines(keepends=True)))) - 1 if name.endswith(".csv") else len(json.loads(text)["data"])
        endpoint = urlparse(metadata[name]["source"]).path
        print(f"{name}: {n} rows from {endpoint}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
