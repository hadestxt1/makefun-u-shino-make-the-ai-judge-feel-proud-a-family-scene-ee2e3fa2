# u-shino-make-the-ai-judge-feel-proud-a-family-scene-ee2e3fa2
# One short family scene, written to /output/entry.txt (or
# $MAKEFUN_OUTPUT_DIR when set). Standard library only, deterministic:
# every run writes the same bytes. The text is UTF-8, 1 to 280
# characters, not only white space, on a single line.

import os

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

SCENE = (
    "Dad slid Mum the burnt toast like a peace treaty; she buttered "
    "both sides, took a bite, and said, 'See? Even your disasters "
    "taste better shared.'"
)

with open(os.path.join(OUTPUT_DIR, "entry.txt"), "wb") as handle:
    handle.write(SCENE.encode("utf-8"))
