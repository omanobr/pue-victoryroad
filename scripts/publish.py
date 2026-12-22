#!/usr/bin/env python3
"""Publishes here the current PS5 title without the game, PUE-<version>-PS5.zip (PUE: P- Ultimate Evolved): a folder for
/data/homebrew/ whose launcher downloads the game on the first start and keeps the game and the title up to date.

The title is made in the PS5 project's own (private) repository. This takes its newest release, checks that the zip
carries nothing of the game, gives it its public name and makes a release here, so the Latest release always has the
current one. A test build (a pre-release there, newer than the last normal one) becomes a pre-release here.
Nothing is published when nothing changed, so it can run every hour. (The Switch build is no longer published here.)

Runs in the "Publicar as builds" workflow (.github/workflows/publish.yml) with the PBA_READ_TOKEN secret (reads
the private repositories; the workflow's own token writes the releases here), or on a PC where gh is logged in:
  python scripts/publish.py [--dry-run]
"""
import json
import os
import re
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

PUBLIC = "omanobr/pue-victoryroad"
CONSOLES = {  # public suffix: where the titles come from and the name of the zip there (since 0.5.2)
    "PS5": ("PS5", "omanobr/victoryroad-pba-ps5", re.compile(r"^PUE-PS5-Titulo-(?P<v>\d+(?:\.\d+)+)\.zip$")),
}
GAME = "PUE"  # the public name of the files; no trademark in public text
# Never published, inside a zip: the game, or its code outside the fix packs.
NOT_PUBLIC = ("game.pck", ".gd", ".gdc")
DRY = "--dry-run" in sys.argv


def gh(*args: str, public: bool = False) -> str:
    env = dict(os.environ)
    if public and env.get("GH_PUBLIC_TOKEN"):
        env["GH_TOKEN"] = env["GH_PUBLIC_TOKEN"]
    r = subprocess.run(["gh", *args], capture_output=True, text=True, encoding="utf-8", env=env)
    if r.returncode:
        raise SystemExit(f"gh {' '.join(args[:3])}: {r.stderr.strip()}")
    return r.stdout


def releases(repo: str, public: bool = False) -> list[dict]:
    return json.loads(gh("api", f"repos/{repo}/releases?per_page=50", public=public))


def builds(repo: str, pattern: re.Pattern) -> tuple[list[dict], dict | None]:
    """(the normal builds, newest first; the newest test build if it is newer than all of them), each as
    {version, tag, asset, notes}."""
    normals, test = [], None
    for rel in releases(repo):  # newest first
        if rel["draft"]:
            continue
        asset = next((a["name"] for a in rel["assets"] if pattern.match(a["name"])), None)
        if not asset:
            continue  # engine/runtime pre-releases have other assets
        b = {"version": pattern.match(asset)["v"], "tag": rel["tag_name"], "asset": asset,
             "notes": rel["body"] or ""}
        if rel["prerelease"]:
            if not normals and test is None:
                test = b
        else:
            normals.append(b)
    return normals, test


def public_notes(text: str) -> str:
    lines = [ln for ln in text.splitlines()
             if "Full Changelog" not in ln and "github.com/omanobr/victoryroad" not in ln and "Generated with" not in ln]
    text = "\n".join(lines).strip()
    if text.startswith("#"):  # a title of its own: the section here already has one
        text = text.split("\n", 1)[1].strip() if "\n" in text else ""
    text = re.sub(r"Pok[eé]mon Ultimate Evolved", "PUE", text)
    return re.sub(r"Pok[eé]mon Battle Advanced", "PBA", text) or "Veja o README."


def section(key: str, normals: list[dict], before: str | None) -> str:
    """A console's part of the release notes: what changed since the version the last public release had (every
    version in between, when several came out), or its notes folded away when it did not change."""
    name, cur = CONSOLES[key][0], normals[0]
    if before == cur["version"]:
        return (f"## {name} {cur['version']} (sem mudança)\n\nO mesmo da release anterior.\n\n<details><summary>"
                f"O que a {cur['version']} trouxe</summary>\n\n{public_notes(cur['notes'])}\n\n</details>")
    new = []
    for b in normals:
        if b["version"] == before or len(new) == 5:
            break
        new.append(b)
    if before is None or len(new) == 1:  # first time here, or one version since the last release
        return f"## {name} {cur['version']}\n\n{public_notes(cur['notes'])}"
    return f"## {name} {cur['version']}\n\nNovidades desde a {before}:\n\n" + "\n\n".join(
        f"### {b['version']}\n\n{public_notes(b['notes'])}" for b in new)


def fetch(key: str, b: dict, folder: Path) -> list[Path]:
    """The title's zip under its public name; none when it carries the game or has no engine."""
    _, repo, _ = CONSOLES[key]
    gh("release", "download", b["tag"], "--repo", repo, "--pattern", b["asset"], "--dir", str(folder), "--clobber")
    src = folder / b["asset"]
    names = zipfile.ZipFile(src).namelist()
    bad = sorted(n for n in names if n.endswith(NOT_PUBLIC))
    if bad or not any(n.endswith("/eboot.bin") for n in names):
        print(f"  {key} {b['version']}: NÃO publicado, o zip traz o que não é público ou não traz a engine {bad[:1]}")
        return []
    out = folder / f"{GAME}-{b['version']}-{key}.zip"
    src.replace(out)
    return [out]


def main() -> int:
    if os.environ.get("CI") and not os.environ.get("GH_TOKEN"):
        print("sem o segredo PBA_READ_TOKEN: nada a fazer (veja o README, seção Publicação)")
        return 0
    public = releases(PUBLIC, public=True)
    have = {r["tag_name"] for r in public}
    # The versions the last normal public release has (its tag: "ps5-0.5.0").
    last = next((r["tag_name"] for r in public if not r["draft"] and not r["prerelease"]), "")
    before = dict(part.split("-", 1) for part in last.split("_") if "-" in part)
    found = {key: builds(repo, pat) for key, (_, repo, pat) in CONSOLES.items()}
    for key, (normals, test) in found.items():
        print(f"{CONSOLES[key][0]}: normal {normals[0]['version'] if normals else None}, "
              f"teste {test and test['version']}, na última release daqui {before.get(key.lower())}")
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        # The normal release: the current build of every console.
        normal = {k: ns[0] for k, (ns, _) in found.items() if ns}
        tag = "_".join(f"{k.lower()}-{b['version']}" for k, b in normal.items())
        if normal and tag not in have:
            files = {k: fetch(k, b, folder) for k, b in normal.items()}
            files = {k: f for k, f in files.items() if f}
            tag = "_".join(f"{k.lower()}-{normal[k]['version']}" for k in files)
            if files and tag not in have:
                title = " · ".join(f"{CONSOLES[k][0]} {normal[k]['version']}" for k in files)
                notes = ("O título pronto para PS5, sem o jogo: extraia o zip, copie a pasta para `/data/homebrew/` e abra. O "
                         "launcher baixa o jogo na primeira abertura. O tutorial está no README.\n\n") + "\n\n".join(
                    section(k, found[k][0], before.get(k.lower())) for k in files)
                notes += ("\n\nO arquivo não traz o jogo: ele vem do servidor do Lyran "
                          "(servidor do jogo no Discord: https://discord.gg/NAy8W3H33W).")
                notes += "\n\n🤖 Generated with [Claude Code](https://claude.com/claude-code)"
                print(f"publicando {tag}: {', '.join(f.name for fs in files.values() for f in fs)}")
                if DRY:
                    print("---- notas ----\n" + notes + "\n---------------")
                else:
                    (folder / "notes.md").write_text(notes, encoding="utf-8")
                    gh("release", "create", tag, *(str(f) for fs in files.values() for f in fs), "--repo", PUBLIC, "--title", title,
                       "--notes-file", str(folder / "notes.md"), "--latest", public=True)
        # Test builds: a pre-release each, not Latest.
        for key, (_, test) in found.items():
            if not test:
                continue
            ttag = f"{key.lower()}-{test['version']}-teste"
            if ttag in have:
                continue
            fs = fetch(key, test, folder)
            if fs:
                print(f"publicando {ttag} (teste): {', '.join(f.name for f in fs)}")
                if not DRY:
                    (folder / "notes.md").write_text(
                        f"Versão de teste do {CONSOLES[key][0]}. A versão normal é a da release Latest.\n\n"
                        + public_notes(test["notes"]), encoding="utf-8")
                    gh("release", "create", ttag, *map(str, fs), "--repo", PUBLIC, "--title",
                       f"{CONSOLES[key][0]} {test['version']} (teste)", "--notes-file", str(folder / "notes.md"),
                       "--prerelease", "--latest=false", public=True)
    print("pronto")
    return 0


if __name__ == "__main__":
    sys.exit(main())
