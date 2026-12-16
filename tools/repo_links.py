"""List relative inline file links in the workshop's Markdown files."""

import argparse
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

INLINE_LINK = re.compile(r"\[[^\]\n]+\]\(([^\s()]+)\)")


def local_targets(document: Path, root: Path):
    """Yield the checkout-relative targets in simple Markdown links outside fences."""
    fence = None
    for line in document.read_text(encoding="utf-8").splitlines():
        stripped = line.lstrip()
        marker = re.match(r"`{3,}|~{3,}", stripped)
        if fence:
            if marker and marker.group().startswith(fence) and not stripped[marker.end():].strip():
                fence = None
            continue
        if marker:
            fence = marker.group()
            continue
        for match in INLINE_LINK.finditer(line):
            url = urlsplit(match.group(1))
            if url.scheme or url.netloc or not url.path or url.path.startswith("/"):
                continue
            target = (document.parent / unquote(url.path)).resolve()
            if target.is_relative_to(root):
                yield target.relative_to(root)


def link_inventory(documents, root: Path):
    for document in documents:
        for target in local_targets(document, root):
            yield document.relative_to(root), target


def missing_links(documents, root: Path):
    for document in documents:
        for target in local_targets(document, root):
            if not (root / target).exists():
                yield document.relative_to(root), target


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--missing", action="store_true", help="show missing targets only")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    documents = sorted(file for file in root.rglob("*.md") if not any(
        part.startswith(".") for part in file.relative_to(root).parts
    ))
    links = missing_links(documents, root) if args.missing else link_inventory(documents, root)
    found = False
    for document, target in links:
        found = True
        print(f"{document} → {target}")
    return int(args.missing and found)


if __name__ == "__main__":
    raise SystemExit(main())
