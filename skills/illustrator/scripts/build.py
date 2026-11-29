#!/usr/bin/env python3
"""Build an illustrator page.

Usage: build.py <dir>
Reads <dir>/page.html, replaces every <!-- d2:NAME --> with the SVG compiled from
<dir>/diagrams/NAME.d2, and writes <dir>.html (next to the dir).
"""
import pathlib
import re
import subprocess
import sys
import tempfile

LAYOUT = "elk"


def compile_d2(src: pathlib.Path) -> str:
    with tempfile.TemporaryDirectory() as tmp:
        out = pathlib.Path(tmp) / "out.svg"
        r = subprocess.run(
            ["d2", f"--layout={LAYOUT}", "--pad=10", str(src), str(out)],
            capture_output=True, text=True,
        )
        if r.returncode != 0:
            raise RuntimeError(f"{src}:\n{r.stderr.strip()}")
        svg = out.read_text()
    return re.sub(r"^<\?xml[^>]*\?>\s*", "", svg)


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__, file=sys.stderr)
        return 2
    root = pathlib.Path(sys.argv[1]).resolve()
    page = (root / "page.html").read_text()
    errors = []

    def repl(m: re.Match) -> str:
        name = m.group(1)
        src = root / "diagrams" / f"{name}.d2"
        if not src.exists():
            errors.append(f"missing diagram: {src}")
            return m.group(0)
        try:
            return compile_d2(src)
        except RuntimeError as e:
            errors.append(str(e))
            return m.group(0)

    built = re.sub(r"<!--\s*d2:([\w.-]+)\s*-->", repl, page)
    if errors:
        print("\n\n".join(errors), file=sys.stderr)
        return 1
    out = root.with_suffix(".html")
    out.write_text(built)
    print(out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
