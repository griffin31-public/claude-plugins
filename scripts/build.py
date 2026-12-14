# /// script
# requires-python = ">=3.11"
# dependencies = ["jsonschema>=4"]
# ///
"""Build the Griffin31 plugin packages for ChatGPT/Codex and Copilot Cowork.

The Claude plugin in the repo root is the source: skills/, .claude-plugin/plugin.json
(name and version) and .claude-plugin/icon.png. Each target adds its own
files from packaging/<target>/ and writes dist/griffin31-<target>-<version>.zip.

    uv run scripts/build.py chatgpt|cowork|all [--check]
"""

import argparse
import json
import re
import shutil
import sys
import urllib.request
import zipfile
from pathlib import Path

import jsonschema

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
PACKAGING = ROOT / "packaging"
SOURCE = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text())
VERSION = SOURCE["version"]

# The skills tell Claude users how to connect. Each target gets its own wording.
CLAUDE_NOT_CONNECTED = (
    "Griffin31 isn't connected. In Claude Code, run /mcp and sign in to the Griffin31 server. "
    "In Claude chat, connect Griffin31 under Connectors. Then ask me again."
)
NOT_CONNECTED = {
    "chatgpt": "Griffin31 isn't connected. Connect the Griffin31 plugin and sign in with your Microsoft account. Then ask me again.",
    "cowork": "Griffin31 isn't connected. In Cowork, open Plugins, connect Griffin31 and sign in with your Microsoft account. Then ask me again.",
}

SCHEMAS = {
    "chatgpt": {
        "plugin.json": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json",
        "mcp.json": "https://agent-plugins.org/schemas/1.0.0/mcp.schema.json",
    },
    "cowork": {
        "manifest.json": "https://developer.microsoft.com/json-schemas/teams/v1.29/MicrosoftTeams.schema.json",
    },
}


def write_json(path: Path, data: dict) -> None:
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")


def copy_skills(stage: Path, target: str) -> list[str]:
    names = []
    for skill in sorted((ROOT / "skills").iterdir()):
        if not (skill / "SKILL.md").is_file():
            continue
        dest = stage / "skills" / skill.name
        shutil.copytree(skill, dest)
        text = (dest / "SKILL.md").read_text()
        if CLAUDE_NOT_CONNECTED in text:
            (dest / "SKILL.md").write_text(text.replace(CLAUDE_NOT_CONNECTED, NOT_CONNECTED[target]))
        names.append(skill.name)
    return names


def stage_chatgpt(stage: Path) -> None:
    plugin = json.loads((PACKAGING / "chatgpt" / "plugin.json").read_text())
    for key in ("name", "version", "author", "homepage", "repository", "license", "keywords"):
        plugin[key] = SOURCE[key]
    write_json(stage / "plugin.json", plugin)
    shutil.copy(PACKAGING / "chatgpt" / "mcp.json", stage / "mcp.json")
    (stage / "assets").mkdir()
    shutil.copy(ROOT / ".claude-plugin" / "icon.png", stage / "assets" / "icon.png")
    copy_skills(stage, "chatgpt")


def stage_cowork(stage: Path) -> None:
    manifest = json.loads((PACKAGING / "cowork" / "manifest.json").read_text())
    manifest["version"] = VERSION
    names = copy_skills(stage, "cowork")
    manifest["agentSkills"] = [{"folder": f"./skills/{name}"} for name in names]
    write_json(stage / "manifest.json", manifest)
    for icon in ("color.png", "outline.png"):
        shutil.copy(PACKAGING / "cowork" / icon, stage / icon)


def check(target: str, stage: Path) -> list[str]:
    errors = []
    for name, url in SCHEMAS[target].items():
        with urllib.request.urlopen(url) as response:
            schema = json.load(response)
        data = json.loads((stage / name).read_text())
        if name == "mcp.json":
            # OpenAI's docs put sign-in on the server entry, in extensions["com.openai"].auth,
            # which the Agent Plugins 1.0.0 schema doesn't allow. This ZIP is only for OpenAI,
            # so check that block against OpenAI's required fields, then the rest against the schema.
            for key, server in data["mcpServers"].items():
                extensions = server.pop("extensions", {})
                auth = extensions.get("com.openai", {}).get("auth", {})
                if set(extensions) - {"com.openai"} or set(extensions.get("com.openai", {})) - {"auth"}:
                    errors.append(f"mcp.json {key}: extensions may hold only com.openai.auth")
                if auth.get("type") != "oauth" or not all(
                    auth.get(f) for f in ("authorizationUrl", "tokenUrl")
                ) or not auth.get("client", {}).get("mode"):
                    errors.append(f"mcp.json {key}: com.openai.auth needs type oauth, authorizationUrl, tokenUrl and client.mode")
        validator = jsonschema.validators.validator_for(schema)(schema)
        errors += [f"{name} {list(e.path)}: {e.message[:200]}" for e in validator.iter_errors(data)]
    # Cowork and the Agent Skills standard: the skill name is the folder name, in kebab-case.
    for skill_md in sorted(stage.glob("skills/*/SKILL.md")):
        match = re.search(r"^name:\s*(\S+)\s*$", skill_md.read_text(), re.M)
        folder = skill_md.parent.name
        if not match or match.group(1) != folder or not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", folder):
            errors.append(f"{skill_md.relative_to(stage)}: name must match the folder, in kebab-case")
        if CLAUDE_NOT_CONNECTED in skill_md.read_text():
            errors.append(f"{skill_md.relative_to(stage)}: still has the Claude sign-in text")
    return errors


def build(target: str, run_check: bool) -> Path:
    stage = DIST / target
    shutil.rmtree(stage, ignore_errors=True)
    stage.mkdir(parents=True)
    {"chatgpt": stage_chatgpt, "cowork": stage_cowork}[target](stage)

    if run_check:
        errors = check(target, stage)
        if errors:
            sys.exit(f"{target}: check failed\n  " + "\n  ".join(errors))

    archive = DIST / f"griffin31-{target}-{VERSION}.zip"
    archive.unlink(missing_ok=True)
    with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as zf:
        for path in sorted(p for p in stage.rglob("*") if p.is_file()):
            zf.write(path, path.relative_to(stage))
    return archive


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("target", choices=["chatgpt", "cowork", "all"])
    parser.add_argument("--check", action="store_true", help="validate the manifests against their schemas")
    args = parser.parse_args()
    for target in ["chatgpt", "cowork"] if args.target == "all" else [args.target]:
        archive = build(target, args.check)
        print(f"{target}: {archive.relative_to(ROOT)}" + (" (checked)" if args.check else ""))


if __name__ == "__main__":
    main()
