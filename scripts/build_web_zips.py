#!/usr/bin/env python3
"""Build standalone claude.ai / Claude Duet uploadable skill ZIPs for non-tech packs.

Reads the 13 pure non-developer coaching packs under plugins/, trims YAML
descriptions to <= 200 chars, strips Claude Code-only slash-command / repo
references, appends plain-English trigger cues from each pack's commands/*.md,
and writes validated <skill-name>.zip archives to dist/web-skills/.

Dependency-free (Python 3 stdlib only).
"""
import argparse
import json
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGINS_DIR = ROOT / "plugins"
DEFAULT_OUT = ROOT / "dist" / "web-skills"

NON_TECH_PACKS = [
    "ai-beginner-augmentor",
    "office-augmentor",
    "parent-caregiver-augmentor",
    "decision-coach-augmentor",
    "job-seeker-augmentor",
    "educator-augmentor",
    "student-augmentor",
    "healthcare-worker-augmentor",
    "trades-augmentor",
    "solo-founder-augmentor",
    "creator-augmentor",
    "consultant-augmentor",
    "designer-augmentor",
]

DUET_STARTER_SKILLS = [
    ("ai-beginner-augmentor", "first-week-tour"),
    ("ai-beginner-augmentor", "question-coach"),
    ("ai-beginner-augmentor", "answer-checking"),
    ("ai-beginner-augmentor", "privacy-basics"),
]

KEBAB_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
FORBIDDEN_NAME_RE = re.compile(r"claude|anthropic", re.I)

WEB_REPLACEMENTS = [
    (re.compile(r"/plugin\s+marketplace\s+add\s+Krosebrook/augmentor-packs", re.I), "download the matching skill ZIP from the release page"),
    (re.compile(r"/plugin\s+install\s+([a-z0-9-]+)@[a-z0-9-]+", re.I), r"upload the \1 skill ZIP in Customize > Skills"),
    (re.compile(r"\bKrosebrook/augmentor-packs\b", re.I), "the Augmentor Packs release page"),
    (re.compile(r"\bKrosebrook\b"), "the pack maintainer"),
    (re.compile(r"/([a-z0-9-]+):([a-z0-9-]+)"), r'"\2"'),
    (re.compile(r"/(ai-beginner-augmentor|decision-coach-augmentor|student-augmentor)\b"), r"the \1 pack"),
    (re.compile(r"`/plugin`"), "Customize > Skills"),
]


def parse_frontmatter(text: str):
    if not text.startswith("---\n"):
        raise ValueError("SKILL.md must start with YAML frontmatter '---'")
    end = text.find("\n---", 4)
    if end == -1:
        raise ValueError("Unclosed YAML frontmatter")
    raw = text[4:end]
    body = text[end + 4:].lstrip("\n")
    fm = {}
    cur_key = None
    cur_val = []
    for line in raw.splitlines():
        if line and not line[0].isspace() and ":" in line:
            if cur_key is not None:
                fm[cur_key] = " ".join(cur_val).strip()
            k, _, v = line.partition(":")
            cur_key = k.strip()
            v = v.strip()
            if v in (">", "|", ">-", "|-"):
                cur_val = []
            else:
                cur_val = [v.strip('"').strip("'")]
        elif cur_key is not None and line.strip():
            cur_val.append(line.strip())
    if cur_key is not None:
        fm[cur_key] = " ".join(cur_val).strip()
    return fm, body


def clamp_description(desc: str, limit: int = 200) -> str:
    clean = re.sub(r"\s+", " ", desc).replace('\\"', "'").replace("\\'", "'").replace('"', "'").replace("\\", "").strip()
    if len(clean) <= limit:
        return clean
    cut = clean[: limit - 1]
    for sep in (". ", "; "):
        idx = cut.rfind(sep)
        if idx >= 80:
            return cut[: idx + 1].strip()
    idx = cut.rfind(" ")
    if idx >= 60:
        return cut[:idx].rstrip(" ,;:-") + "."
    return cut.rstrip(" ,;:-") + "."


def clean_body_for_web(body: str) -> str:
    out = body
    for pat, repl in WEB_REPLACEMENTS:
        out = pat.sub(repl, out)
    return out


def collect_pack_command_cues(pack_dir: Path) -> list[tuple[str, str]]:
    cmd_dir = pack_dir / "commands"
    if not cmd_dir.exists():
        return []
    cues = []
    for md in sorted(cmd_dir.glob("*.md")):
        text = md.read_text(encoding="utf-8", errors="replace")
        desc = ""
        if text.startswith("---\n"):
            try:
                fm, _ = parse_frontmatter(text)
                desc = fm.get("description", "")
            except ValueError:
                pass
        label = md.stem.replace("-", " ")
        if desc:
            cues.append((label, clamp_description(desc, 140)))
    return cues


def yaml_quote(s: str) -> str:
    escaped = s.replace("\\", "\\\\").replace('"', '\\"')
    return f'"{escaped}"'


def build_skill_md(name: str, desc: str, body: str, cues: list[tuple[str, str]]) -> str:
    web_desc = clamp_description(desc, 200)
    web_body = clean_body_for_web(body).rstrip()
    parts = [
        "---",
        f"name: {name}",
        f"description: {yaml_quote(web_desc)}",
        "---",
        "",
        web_body,
    ]
    if cues:
        parts.extend([
            "",
            "## Quick Ways to Ask in Claude or Claude Duet",
            "",
            "You do not need slash commands. Ask in plain English using phrases like:",
        ])
        for label, cue_desc in cues:
            parts.append(f'- **"{label}"**: {cue_desc}')
    parts.append("")
    return "\n".join(parts)


def validate_zip(zip_path: Path, expected_name: str):
    with zipfile.ZipFile(zip_path, "r") as zf:
        names = zf.namelist()
        expected_entry = f"{expected_name}/SKILL.md"
        if expected_entry not in names:
            raise AssertionError(f"{zip_path}: missing {expected_entry}")
        for entry in names:
            if not entry.startswith(f"{expected_name}/"):
                raise AssertionError(f"{zip_path}: unexpected root entry {entry}")
        content = zf.read(expected_entry).decode("utf-8")
        fm, _ = parse_frontmatter(content)
        s_name = fm.get("name", "")
        s_desc = fm.get("description", "")
        if s_name != expected_name or len(s_name) > 64 or not KEBAB_RE.match(s_name):
            raise AssertionError(f"{zip_path}: invalid name '{s_name}'")
        if FORBIDDEN_NAME_RE.search(s_name):
            raise AssertionError(f"{zip_path}: forbidden token in name '{s_name}'")
        if not s_desc or len(s_desc) > 200:
            raise AssertionError(f"{zip_path}: description length {len(s_desc)} out of range (1..200)")


def main() -> int:
    parser = argparse.ArgumentParser(description="Build standalone claude.ai / Duet skill ZIPs.")
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT, help="Output directory")
    parser.add_argument("--starter-only", action="store_true", help="Only build the 4-skill Duet starter set")
    args = parser.parse_args()

    out_dir: Path = args.out
    out_dir.mkdir(parents=True, exist_ok=True)
    starter_dir = out_dir / "claude-duet-starter"
    starter_dir.mkdir(parents=True, exist_ok=True)

    packs = ["ai-beginner-augmentor"] if args.starter_only else NON_TECH_PACKS
    manifest = {"built": 0, "starter": [], "packs": {}}

    for pack in packs:
        pack_dir = PLUGINS_DIR / pack
        skills_dir = pack_dir / "skills"
        if not skills_dir.exists():
            continue
        cues = collect_pack_command_cues(pack_dir)
        pack_out = out_dir / pack
        pack_out.mkdir(parents=True, exist_ok=True)
        manifest["packs"][pack] = []

        for skill_md in sorted(skills_dir.rglob("SKILL.md")):
            folder_name = skill_md.parent.name
            if args.starter_only and (pack, folder_name) not in DUET_STARTER_SKILLS:
                continue
            raw = skill_md.read_text(encoding="utf-8")
            fm, body = parse_frontmatter(raw)
            skill_name = fm.get("name", folder_name)
            rendered = build_skill_md(skill_name, fm.get("description", ""), body, cues)

            zip_path = pack_out / f"{skill_name}.zip"
            with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
                zf.writestr(f"{skill_name}/SKILL.md", rendered)
            validate_zip(zip_path, skill_name)

            manifest["built"] += 1
            manifest["packs"][pack].append(f"{skill_name}.zip")

            if (pack, skill_name) in DUET_STARTER_SKILLS:
                s_zip = starter_dir / f"{skill_name}.zip"
                s_zip.write_bytes(zip_path.read_bytes())
                validate_zip(s_zip, skill_name)
                manifest["starter"].append(f"{skill_name}.zip")

    (out_dir / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(f"OK: built and validated {manifest['built']} web skill ZIPs ({len(manifest['starter'])} in claude-duet-starter/) -> {out_dir}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
