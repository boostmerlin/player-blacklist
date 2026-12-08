"""Build a local CurseForge ZIP from the ListaNegra folder."""

import argparse
import re
import tempfile
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

OUTPUT_DIR = Path(__file__).resolve().parent
ADDON_DIR = OUTPUT_DIR.parent / "ListaNegra"
UPSTREAM_PROJECT_ID = 1812326


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project-id", type=int, help="Override the CurseForge project ID in ListaNegra.toc")
    project_id = parser.parse_args().project_id
    if project_id is not None and (project_id < 1 or project_id == UPSTREAM_PROJECT_ID):
        parser.error("Use the positive numeric ID of the fork's own CurseForge project.")

    toc_path = ADDON_DIR / "ListaNegra.toc"
    if not toc_path.is_file():
        parser.error("Place this script in the curseforge folder beside ListaNegra.")
    source_toc = toc_path.read_text(encoding="utf-8-sig")
    match = re.search(r"^## Version:[ \t]*([A-Za-z0-9][A-Za-z0-9._-]*)[ \t]*$",
                      source_toc, re.MULTILINE)
    if not match:
        parser.error("ListaNegra.toc must contain a valid Version header.")
    version = match.group(1)

    if project_id is None:
        id_header = re.search(r"^## X-Curse-Project-ID:[ \t]*([1-9][0-9]*)[ \t]*$",
                              source_toc, re.MULTILINE)
        if id_header and int(id_header.group(1)) != UPSTREAM_PROJECT_ID:
            project_id = int(id_header.group(1))

    fields = {
        "Title": "Merlin’s Player Blacklist",
        "Title-zhCN": "玩家黑名单（简中修订版）",
        "Author": "AndresNG97 (original), boostmerlin (zhCN fork)",
        "X-Website": "https://github.com/boostmerlin/player-blacklist",
    }
    if project_id is not None:
        fields["X-Curse-Project-ID"] = str(project_id)
    replaced = tuple(f"## {name}:" for name in {*fields, "X-Curse-Project-ID"})
    new_headers = [f"## {name}: {value}" for name, value in fields.items()]
    body = [line for line in source_toc.splitlines() if not line.startswith(replaced)]
    manifest = ("\n".join(new_headers + body) + "\n").encode("utf-8")

    destination = OUTPUT_DIR / f"ListaNegra-{version}-CurseForge.zip"
    with tempfile.TemporaryDirectory(dir=OUTPUT_DIR) as staging:
        temporary = Path(staging) / destination.name
        with ZipFile(temporary, "w") as package:
            for path in sorted(ADDON_DIR.rglob("*")):
                relative = path.relative_to(ADDON_DIR.parent)
                if not path.is_file() or path.is_symlink() or any(part.startswith(".") for part in relative.parts):
                    continue
                content = manifest if path == toc_path else path.read_bytes()
                info = ZipInfo(relative.as_posix())
                info.create_system = 3
                info.external_attr = 0o100644 << 16
                package.writestr(info, content, compress_type=ZIP_DEFLATED)
        temporary.replace(destination)
    print(destination)


if __name__ == "__main__":
    main()
