#!/usr/bin/env python3
"""Build the list of Harper language plugins from GitHub repositories.

A repository is listed when it carries the topic `harper-language-plugin`, its
latest release has a file `harper-<id>.wasm` with a checksum `harper-<id>.wasm.sha256`,
and it states its licence. Nothing is downloaded; the list only links to the releases.

Usage:
    build_list.py [--repos owner/name,...] [--json FILE] [--readme FILE]

`--json` writes the list as JSON. `--readme` replaces the part of FILE between the
lines `<!-- list:start -->` and `<!-- list:end -->` with a table.

`--repos` skips the topic search and is meant for testing.
Needs a token in GITHUB_TOKEN (or GH_TOKEN) only to avoid the anonymous rate limit.
"""
import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

TOPIC = "harper-language-plugin"
API = "https://api.github.com"
WASM = re.compile(r"^harper-([a-z]{2,3}(?:-[a-z0-9]+)*)\.wasm$")
REVIEW = re.compile(r"reviewed by (?:a )?native speakers?", re.I)


def get(path, params=None):
    url = API + path + ("?" + urllib.parse.urlencode(params) if params else "")
    req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json",
                                               "User-Agent": "harper-language-list"})
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        req.add_header("Authorization", "Bearer " + token)
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return None
        raise


def repos_by_topic():
    out, page = [], 1
    while True:
        r = get("/search/repositories", {"q": "topic:" + TOPIC, "per_page": 100, "page": page})
        out += [i["full_name"] for i in r["items"]]
        if len(out) >= r["total_count"] or not r["items"]:
            return sorted(set(out))
        page += 1


def entry(full_name):
    """Return (entry, None) for a listable repository, or (None, reason)."""
    repo = get("/repos/" + full_name)
    if repo is None:
        return None, "repository not found"
    if repo.get("archived"):
        return None, "repository is archived"
    rel = get("/repos/" + full_name + "/releases/latest")
    if rel is None:
        return None, "no release"
    assets = {a["name"]: a for a in rel.get("assets", [])}
    wasm = [n for n in assets if WASM.match(n)]
    if not wasm:
        return None, "latest release has no harper-<id>.wasm"
    plugins = []
    for name in sorted(wasm):
        if name + ".sha256" not in assets:
            return None, "missing " + name + ".sha256"
        plugins.append({
            "id": WASM.match(name).group(1),
            "file": name,
            "size": assets[name]["size"],
            "download": assets[name]["browser_download_url"],
            "sha256": assets[name + ".sha256"]["browser_download_url"],
        })
    lic = (repo.get("license") or {}).get("spdx_id")
    if not lic or lic == "NOASSERTION":
        lic = None
    # A dictionary under another licence ships its text with the release.
    extra = sorted(n for n in assets if n.upper().startswith("LICENSE"))
    if not lic and not extra:
        return None, "no licence stated"
    desc = repo.get("description") or ""
    return {
        "repository": full_name,
        "url": repo["html_url"],
        "description": desc,
        "licence": lic,
        "licence_files": extra,
        "release": rel["tag_name"],
        "released": (rel.get("published_at") or "")[:10],
        "reviewed_by_native_speaker": True if REVIEW.search(desc) else None,
        "plugins": plugins,
    }, None


START, END = "<!-- list:start -->", "<!-- list:end -->"


def cell(text):
    return str(text).replace("|", "\\|").replace("\n", " ").strip()


def table(entries, skipped):
    rows = ["| Language | Project | Download | Licence | Released | Reviewed by a native speaker |",
            "|---|---|---|---|---|---|"]
    count = 0
    for x in entries:
        for p in x["plugins"]:
            count += 1
            lic = cell(x["licence"] or "see files")
            if x["licence_files"]:
                lic += " (see " + cell(", ".join(x["licence_files"])) + ")"
            rows.append("| `%s` | [%s](%s)<br>%s | [%s](%s) (%.0f MB), [sha256](%s) | %s | %s<br>%s | %s |" % (
                cell(p["id"]), cell(x["repository"]), x["url"], cell(x["description"]),
                cell(p["file"]), p["download"], p["size"] / 1e6, p["sha256"],
                lic, cell(x["released"]), cell(x["release"]),
                "yes" if x["reviewed_by_native_speaker"] else "not stated"))
    rows.append("")
    rows.append("%d plugins. Repositories with the topic that are not listed: %s." % (
        count, cell("; ".join("%s (%s)" % s for s in skipped)) if skipped else "none"))
    return "\n".join(rows)


def update_readme(path, text):
    with open(path, encoding="utf-8") as f:
        old = f.read()
    if old.count(START) != 1 or old.count(END) != 1 or old.index(START) > old.index(END):
        sys.exit("%s: expected one %s before one %s" % (path, START, END))
    new = old[:old.index(START) + len(START)] + "\n" + text + "\n" + old[old.index(END):]
    with open(path, "w", encoding="utf-8") as f:
        f.write(new)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repos")
    ap.add_argument("--json")
    ap.add_argument("--readme")
    a = ap.parse_args()
    names = a.repos.split(",") if a.repos else repos_by_topic()
    entries, skipped = [], []
    for n in names:
        x, why = entry(n.strip())
        if x:
            entries.append(x)
        else:
            skipped.append((n.strip(), why))
    entries.sort(key=lambda x: (x["plugins"][0]["id"], x["repository"]))
    if a.json:
        with open(a.json, "w", encoding="utf-8") as f:
            json.dump({"topic": TOPIC, "plugins": entries}, f, indent=2, ensure_ascii=False)
            f.write("\n")
    if a.readme:
        update_readme(a.readme, table(entries, skipped))
    print("listed %d, skipped %d" % (len(entries), len(skipped)))
    for s in skipped:
        print("  skipped %s: %s" % s)
    return 0


if __name__ == "__main__":
    sys.exit(main())
