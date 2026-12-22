# SPDX-License-Identifier: MIT
"""Validate the public research register. Standard library only."""
import csv
import datetime as dt
import re
import sys
from pathlib import Path
from urllib.parse import parse_qsl, urlparse

ROOT = Path(__file__).resolve().parents[1]
SCHEMAS = {
    "register.csv": "entity_name,parent_or_group,sector,current_status,incident_type,root_supplier,first_disclosed,last_updated,first_logged_entry,source_tier,summary_notes,source_url,archive_url",
    "suppliers.csv": "supplier_name,service_category,incident_date_or_window,first_disclosed,status,downstream_count_tracked,summary_notes,primary_source_url",
    "sources.csv": "source_id,entity_or_topic,publisher,source_tier,published_date,url,archive_url,verified_date",
}
STATUSES = set("confirmed_data_exposure confirmed_incident_data_unconfirmed confirmed_incident_no_data_exposed unverified_report unverified_criminal_claim precautionary_shutdown".split())
TYPES = set("direct_incident supplier_exposure vishing_social_engineering criminal_claim precautionary_disruption operational_disruption".split())
TIERS = set("primary_notice asx_filing government_regulator media_quoting_customer_notice media_secondary unverified_claim baseline_transcript_pending_primary".split())
BANNED = {"regis resources", "bendigo & district aboriginal co-operative", "bendigo & district aboriginal co-operative / bdac", "bdac", "nando's", "grill'd", "chatime", "schnitz", "gong cha", "noodle box", "papparich", "oakberry", "walker's doughnuts", "pretzel australia", "hog's breath cafe"}
TRACK = re.compile(r"[?&](?:utm_[a-z0-9_]+|fbclid|gclid|msclkid|dclid|mc_cid|mc_eid)=", re.I)
ARTIFACT = re.compile(r"(?:ABC\s+News|Chung Wah Community Care|billabong\.gorgias\.help)\+\d+\b", re.I)
errors = []

def check(condition, label):
    if not condition:
        errors.append(label)

def iso(value, optional=False, undated=False):
    if optional and not value:
        return True
    if undated and value == "undated":
        return True
    try:
        return bool(re.fullmatch(r"\d{4}-\d{2}-\d{2}", value)) and dt.date.fromisoformat(value).isoformat() == value
    except (ValueError, TypeError):
        return False

def clean_url(value):
    if not value:
        return True
    try:
        parsed = urlparse(value)
        return (parsed.scheme in {"https", "http"} and bool(parsed.hostname)
                and parsed.username is None and parsed.password is None
                and parsed.hostname not in {"mail.google.com", "gmail.app.goo.gl"}
                and not TRACK.search(value)
                and not any(k.lower().startswith("utm_") or k.lower() in {"fbclid", "gclid", "msclkid", "dclid", "mc_cid", "mc_eid"} for k, _ in parse_qsl(parsed.query)))
    except ValueError:
        return False

def read(name):
    path = ROOT / "data" / name
    try:
        with path.open(encoding="utf-8", newline="") as f:
            data = list(csv.reader(f, strict=True))
    except (OSError, UnicodeError, csv.Error) as exc:
        errors.append(f"{name}: {exc}")
        return []
    header = SCHEMAS[name].split(",")
    check(bool(data) and data[0] == header, f"{name}: header")
    if not data:
        return []
    records = []
    for number, row in enumerate(data[1:], 2):
        check(len(row) == len(header), f"{name}:{number}: ragged row")
        if len(row) == len(header):
            records.append(dict(zip(header, row)))
    return records

def main():
    for filename, marker, minsize in [("LICENSE", "Attribution 4.0 International", 18000), ("LICENSE-CODE", "MIT License", 1000)]:
        path = ROOT / filename
        check(path.is_file() and path.stat().st_size >= minsize, f"{filename}: missing or truncated")
        if path.is_file():
            check(marker in path.read_text(encoding="utf-8"), f"{filename}: marker")
    check(Path(__file__).read_text(encoding="utf-8").splitlines()[0] == "# SPDX-License-Identifier: MIT", "SPDX header")
    for name in ["README.md", "METHODOLOGY.md", "CHANGELOG.md", "updates/2026-12-17-baseline.md", "updates/2026-12-22.md", ".gitignore", ".github/ISSUE_TEMPLATE/correction.yml", ".github/workflows/validate.yml"]:
        check((ROOT / name).is_file(), f"missing {name}")

    register, suppliers, sources = (read(name) for name in SCHEMAS)
    check(bool(register) and bool(suppliers) and bool(sources), "empty register/catalogue")
    known_sources, source_ids = set(), set()
    for s in sources:
        check(bool(s["url"]) and s["url"] not in known_sources, "source URL missing/duplicate")
        check(bool(s["source_id"]) and s["source_id"] not in source_ids, "duplicate source ID")
        known_sources.add(s["url"])
        source_ids.add(s["source_id"])
        check(s["source_tier"] in TIERS, f"source tier {s['source_id']}")
        for key in ["published_date", "verified_date"]:
            check(iso(s[key], optional=True), f"source date {s['source_id']}:{key}")
        for key in ["url", "archive_url"]:
            check(clean_url(s[key]), f"unclean source URL {s['source_id']}:{key}")

    root_names = {s["supplier_name"] for s in suppliers}
    check(len(root_names) == len(suppliers) and "" not in root_names, "duplicate or blank supplier")
    seen = set()
    for r in register:
        name = r["entity_name"]
        key = (name.casefold(), r["root_supplier"].casefold(), r["first_disclosed"])
        check(bool(name) and bool(r["sector"]) and bool(r["summary_notes"]), f"incomplete row {name}")
        check(key not in seen, f"duplicate register key {key}")
        seen.add(key)
        check(name.casefold().replace("’", "'") not in BANNED, f"excluded victim {name}")
        check(r["current_status"] in STATUSES, f"status {name}")
        check(r["incident_type"] in TYPES, f"type {name}")
        check(r["source_tier"] in TIERS, f"tier {name}")
        check(iso(r["first_disclosed"], optional=True, undated=True), f"first disclosed {name}")
        check(iso(r["last_updated"]) and iso(r["first_logged_entry"]), f"record date {name}")
        if iso(r["last_updated"]) and iso(r["first_logged_entry"]):
            check(r["last_updated"] >= r["first_logged_entry"], f"update before logging {name}")
        check(not r["root_supplier"] or r["root_supplier"] in root_names, f"unknown root {name}")
        check(not r["source_url"] or r["source_url"] in known_sources, f"uncatalogued source {name}")
        if r["current_status"].startswith("confirmed"):
            check(bool(r["source_url"]) and r["source_tier"] not in {"unverified_claim", "baseline_transcript_pending_primary"}, f"confirmed record without evidence {name}")
        for field in ["source_url", "archive_url"]:
            check(clean_url(r[field]), f"URL {name}:{field}")

    for s in suppliers:
        name = s["supplier_name"]
        check(s["status"] in STATUSES, f"supplier status {name}")
        check(iso(s["first_disclosed"], optional=True, undated=True), f"supplier date {name}")
        check(clean_url(s["primary_source_url"]) and (not s["primary_source_url"] or s["primary_source_url"] in known_sources), f"supplier source {name}")
        count = len({r["entity_name"] for r in register if r["root_supplier"] == name and r["entity_name"] != name})
        check(s["downstream_count_tracked"] == str(count), f"supplier count {name}")

    for path in ROOT.rglob("*"):
        if not path.is_file() or any(p in {".git", "internal", "__pycache__"} for p in path.relative_to(ROOT).parts):
            continue
        if path.suffix in {".md", ".csv", ".py", ".yml", ".yaml"}:
            try:
                content = path.read_text(encoding="utf-8")
            except UnicodeError:
                errors.append(f"non UTF-8: {path}")
                continue
            check(not ARTIFACT.search(content), f"draft artefact {path.relative_to(ROOT)}")
            if path.suffix in {".md", ".csv"}:
                check(not TRACK.search(content), f"tracking parameter {path.relative_to(ROOT)}")
    if errors:
        for error in errors:
            print(f"FAIL: {error}", file=sys.stderr)
        return 1
    print(f"PASS: structural validation; {len(register)} entity-incident rows, {len(suppliers)} supplier/cluster records, {len(sources)} sources. Not a breach count or evidence audit.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
