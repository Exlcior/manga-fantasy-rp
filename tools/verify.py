#!/usr/bin/env python3
"""Check that the published s&box package was made from this repository.

    python tools/verify.py                      code, from Facepunch's public servers
    python tools/verify.py --steam <folder>     code, scene and settings, from the Steam copy too

Needs Python 3.8 or newer and nothing else. It only reads, and changes nothing. See VERIFY.md.
"""
import argparse, gzip, json, re, struct, sys, urllib.request
from pathlib import Path

PACKAGE = "roleplayhub.manga_fantasy_rp"
API = "https://public.facepunch.com/sbox/package/manifest/1/"
ARCHIVE = f".bin/package.{PACKAGE}.cll"

problems = 0


def report(ok, name, detail):
    global problems
    problems += not ok
    print(f"  {'OK  ' if ok else 'DIFF'}  {name}: {detail}")


def download(url):
    request = urllib.request.Request(url, headers={"User-Agent": "manga-fantasy-rp-verify"})
    with urllib.request.urlopen(request, timeout=30) as answer:
        return answer.read()


def crc64(data):
    """The checksum s&box lists for every file (CRC-64/NVME)."""
    crc = 0xFFFFFFFFFFFFFFFF
    for byte in data:
        crc ^= byte
        for _ in range(8):
            crc = (crc >> 1) ^ (0x9A6C9329AC4BC9B5 if crc & 1 else 0)
    return crc ^ 0xFFFFFFFFFFFFFFFF


def text(data):
    """Git may turn line endings into CRLF on Windows, so they don't count."""
    return data.decode("utf-8-sig").replace("\r\n", "\n")


def read_archive(data):
    """A .cll is the C# source itself, gzipped: a header, then blocks each prefixed by their length."""
    data = gzip.decompress(data)
    position = 0

    def block():
        nonlocal position
        size, = struct.unpack_from("<i", data, position)
        position += 4 + size
        return data[position - size:position].decode("utf-8")

    if block() != "GMCA":
        raise ValueError("not an s&box code archive")
    position += 8  # format version
    name = block()
    settings, references, sources, extra, paths = (json.loads(block()) for _ in range(5))
    if position != len(data):
        raise ValueError("unexpected data at the end of the code archive")
    return name, settings, sources + extra, paths


def is_generated(source):
    """s&box adds one file of its own, with the project's name and version. It must hold nothing else."""
    allowed = r'global using [\w. ]+;|\[assembly: [\w.:]+\((?: ?(?:\w+ = )?"[^"]*",?)+ ?\)\]|'
    return all(re.fullmatch(allowed, line) for line in source.split("\n"))


def check_code(archive, repo):
    name, settings, sources, paths = read_archive(archive)
    report(name == PACKAGE, "package name", name)
    report(not settings["AssemblyReferences"] and not paths, "ready-made libraries", "none"
           if not settings["AssemblyReferences"] and not paths else f"{settings['AssemblyReferences']} {paths}")

    ours = {p.relative_to(repo / "Code").as_posix(): p for p in (repo / "Code").rglob("*")
            if p.suffix in (".cs", ".razor") and not {"obj", "bin", "Properties"} & set(p.parts)}
    for source in sources:
        path = source["LocalPath"]
        if path == "/.obj/__compiler_extra.cs":
            ok = is_generated(source["Text"])
            report(ok, path, "written by s&box, names and versions only" if ok else "holds more than names and versions")
        elif path not in ours:
            report(False, path, "published, but not in the repository")
        else:
            same = source["Text"].replace("\r\n", "\n") == text(ours.pop(path).read_bytes())
            report(same, f"Code/{path}", "same" if same else "different from the repository")
    for path in ours:
        report(False, f"Code/{path}", "in the repository, but not published")


def read_scene(data):
    """A compiled scene keeps its JSON in the block named DATA."""
    offset, count = struct.unpack_from("<II", data, 8)
    for i in range(count):
        entry = 8 + offset + 12 * i
        start, size = struct.unpack_from("<II", data, entry + 4)
        if data[entry:entry + 4] == b"DATA":
            return json.loads(data[entry + 4 + start:entry + 4 + start + size])
    raise ValueError("no DATA block in the compiled scene")


def check_steam(folder, archive, repo):
    ours = {}
    for path in (repo / "ProjectSettings").glob("*"):
        ours[f"projectsettings/{path.name}".lower()] = path
    for path in (repo / "Assets").rglob("*.scene"):
        ours[path.relative_to(repo / "Assets").as_posix().lower() + "_c"] = path

    for path in sorted(p for p in folder.rglob("*") if p.is_file()):
        name, data = path.relative_to(folder).as_posix(), path.read_bytes()
        source = ours.pop(name.lower(), None)
        if name.lower() == ARCHIVE:
            same = data == archive
            report(same, name, "same file as on Facepunch's servers" if same else "not the file on Facepunch's servers")
        elif name == "metadata.json":
            project = json.loads(text((repo / "manga_fantasy_rp.sbproj").read_bytes()))
            published = json.loads(json.loads(data)["Meta"])
            changed = [k for k, v in project["Metadata"].items() if published.get(k) != v]
            report(not changed, name, "same settings as the .sbproj" if not changed else f"different: {changed}")
        elif source is None:
            report(False, name, "published, but not in the repository")
        elif name.endswith("_c"):
            same = read_scene(data) == json.loads(text(source.read_bytes()))
            report(same, name, f"same content as {source.relative_to(repo).as_posix()}" if same else "different content")
        else:
            same = text(data) == text(source.read_bytes())
            report(same, name, "same" if same else "different from the repository")
    for name in ours:
        report(False, name, "in the repository, but not published")


def main():
    parser = argparse.ArgumentParser(description="Compare the published s&box package with this repository.")
    parser.add_argument("--revision", type=int, help="a revision number (default: the live one)")
    parser.add_argument("--steam", type=Path, help="Steam's copy, the folder ending in 590830/3864566282")
    parser.add_argument("--repo", type=Path, default=Path(__file__).resolve().parent.parent)
    options = parser.parse_args()
    if options.steam and not options.steam.is_dir():
        sys.exit(f"No such folder: {options.steam}")

    manifest = json.loads(download(API + PACKAGE + (f"/{options.revision}" if options.revision else "")))
    print(f"{PACKAGE}, published {manifest['Created'][:16].replace('T', ' ')} UTC\n\nFacepunch's servers")
    files = {f["path"]: f for f in manifest["Files"]}
    expected = {".bin/manifest.json", f".bin/package.{PACKAGE}.xml", ARCHIVE}
    for path in sorted(files.keys() - expected):
        report(False, path, "a file this check doesn't know")
    archive = download(files[ARCHIVE]["url"])
    intact = len(archive) == files[ARCHIVE]["size"] and f"{crc64(archive):x}" == files[ARCHIVE]["crc"].lstrip("0")
    report(intact, ARCHIVE, "matches its published checksum" if intact else "doesn't match its published checksum")
    check_code(archive, options.repo)

    if options.steam:
        print("\nSteam's copy")
        check_steam(options.steam, archive, options.repo)

    print(f"\n{problems} difference(s) found." if problems else "\nNo difference found.")
    if not options.steam:
        print("The scene and settings weren't checked: add --steam, see VERIFY.md.")
    sys.exit(bool(problems))


if __name__ == "__main__":
    main()
