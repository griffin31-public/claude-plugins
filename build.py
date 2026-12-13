#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.9"
# dependencies = []
# ///

"""Build portable and Microsoft 365 archives with Python 3.9+."""
import argparse
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parent


def read(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


def encode(data):
    return (json.dumps(data, indent=2) + "\n").encode()


def package(path, files):
    path.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(path, "w", ZIP_DEFLATED) as archive:
        for name, data in files.items():
            archive.writestr(name, data)
    with ZipFile(path) as archive:
        if archive.testzip() or set(archive.namelist()) != set(files):
            raise ValueError(f"Archive validation failed for {path}")
    print(path)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT / "dist")
    parser.add_argument("--dcr-reference", help="Microsoft Developer Portal DCR reference ID")
    args = parser.parse_args()
    app = read("microsoft365/manifest.json")
    plugin = read("plugin.json")
    config = read("mcp.json")
    url = config["mcpServers"]["griffin31"]["url"]
    if url != read(".mcp.json")["mcpServers"]["griffin31"]["url"]:
        parser.error("Claude and portable MCP endpoints differ")
    skills = {p.relative_to(ROOT).as_posix(): p.read_bytes()
              for p in sorted((ROOT / "skills").glob("*/SKILL.md"))}
    if not skills or set(skills) != {s["folder"] + "/SKILL.md" for s in app["agentSkills"]}:
        parser.error("Check Microsoft skill declarations against skills/")
    version = plugin["version"]
    app["version"] = version
    variant = "skills"
    if args.dcr_reference is not None:
        ref = args.dcr_reference.strip()
        if not 1 <= len(ref) <= 128:
            parser.error("Provide a Microsoft DCR reference ID of 1 to 128 characters")
        variant = "connected"
        app["agentConnectors"] = [{
            "id": "griffin31",
            "displayName": "Griffin31",
            "toolSource": {"remoteMcpServer": {
                "mcpServerUrl": url,
                "authorization": {"type": "DynamicClientRegistration", "referenceId": ref}
            }}
        }]
    interface = plugin["extensions"]["com.openai"]["interface"]
    interface["logo"] = interface["composerIcon"] = "./assets/icon.png"
    package(args.out / f"griffin31-portable-{version}.zip", {
        **skills, "plugin.json": encode(plugin), "mcp.json": encode(config),
        "assets/icon.png": (ROOT / ".claude-plugin/icon.png").read_bytes(),
        "LICENSE": (ROOT / "LICENSE").read_bytes()
    })
    package(args.out / f"griffin31-m365-{variant}-{version}.zip", {
        **skills, "manifest.json": encode(app),
        **{name: (ROOT / "microsoft365" / name).read_bytes() for name in app["icons"].values()}
    })


if __name__ == "__main__":
    main()
