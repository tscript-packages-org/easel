#!/usr/bin/env python3
"""Writes web-version/easel.tscript: all modules of easel in one file, for the web IDE of the
reference implementation (https://tglas.github.io/tscript/), which has no modules.

    python3 web-version/bundle.py

Run it after every change of src/easel.
"""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "src", "easel")
OUT = os.path.join(ROOT, "web-version", "easel.tscript")

# the modules in the order they are written; the order does not matter to Tscript
MODULES = ["app", "scene", "eventloop", "store", "input", "shapes", "runtime"]

HEADER = """#*
 * easel for the web IDE: all of easel in one file (generated from src/easel by
 * web-version/bundle.py, do not edit it).
 *
 * Add this file to your project in the web IDE and include it at the top of your program:
 *
 * ```
 * include "easel.tscript";
 *
 * class Game : Scene {
 *     public:
 *     function onCreate() { Circle(100, 100, 20, 0.9, 0.2, 0.2); }
 * }
 *
 * run(Game);
 * ```
 *
 * (Without projects, paste this file above your program instead.) All names of the modules
 * easel, easel.shapes and easel.input are here, without imports; the docs of easel apply
 * as they are.
 *#
"""

IMPORT = re.compile(r"^from\s+[\w.]+\s+import\s+[^;]*;\s*\n", re.M)


def read(module):
    with open(os.path.join(SRC, module + ".tscript"), encoding="utf-8") as f:
        text = f.read()
    text = IMPORT.sub("", text)
    text = re.sub(r"\n{3,}", "\n\n\n", text)
    return text.strip() + "\n"


def main():
    parts = [HEADER]
    for module in MODULES:
        parts.append("\n\n# " + "=" * 92 + "\n# easel." + module + "\n# " + "=" * 92 + "\n\n")
        parts.append(read(module))
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write("".join(parts))
    print("wrote", os.path.relpath(OUT, ROOT))


if __name__ == "__main__":
    main()
