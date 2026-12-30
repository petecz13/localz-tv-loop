"""Add (or refresh) the neon border in deploy/loop.html. Safe to run more than once.

    python3 tools/neon_border.py            # add / update
    python3 tools/neon_border.py --remove   # take it back out
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LOOP = ROOT / "deploy" / "loop.html"
JS = ROOT / "tools" / "neon_border.js"
START, END = "<!--NEON-START-->", "<!--NEON-END-->"
HOOK_AFTER = "    curEl = el;\n"
HOOK = "    try { window.__neon && window.__neon(SLIDES[pos].label); } catch (_) {}\n"
SCALE = ("translate(-50%, -50%) scale(' + fitScale + ')", "translate(-50%, -50%) scale(' + fitScale * (window.__frameScale ? window.__frameScale(el._label) : 1) + ')")
BUILD = ("    var el = makeIframe(item.src);\n", "    var el = makeIframe(item.src);\n    el._label = item.label; setTransform(el, '');\n")
SAFE_NORMAL, SAFE_NEON = "var SAFE = 0.94;", "var SAFE = 0.92;"
TPL_RE = re.compile(r'(<script type="__bundler/template">)(.*?)(</script>)', re.S)

src = LOOP.read_text(encoding="utf-8")
m = TPL_RE.search(src)
tpl = json.loads(m.group(2))
tpl = re.sub(re.escape(START) + r".*?" + re.escape(END) + r"\n?", "", tpl, flags=re.S)
tpl = tpl.replace(HOOK, "").replace(SAFE_NEON, SAFE_NORMAL).replace(SCALE[1], SCALE[0]).replace(BUILD[1], BUILD[0])
if "--remove" not in sys.argv:
    if tpl.count(HOOK_AFTER) != 1 or tpl.count(SAFE_NORMAL) != 1 or tpl.count("</body>") != 1 or tpl.count(SCALE[0]) != 1 or tpl.count(BUILD[0]) != 1:
        sys.exit("loop.html layout changed; hook points not found")
    tpl = tpl.replace(HOOK_AFTER, HOOK_AFTER + HOOK).replace(SAFE_NORMAL, SAFE_NEON).replace(*SCALE).replace(*BUILD)
    block = START + "\n<script>\n" + JS.read_text(encoding="utf-8") + "</script>\n" + END + "\n"
    tpl = tpl.replace("</body>", block + "</body>")
LOOP.write_text(src[:m.start(2)] + "\n" + json.dumps(tpl).replace("/", "\\u002F") + "\n" + src[m.end(2):], encoding="utf-8")
print("done")
