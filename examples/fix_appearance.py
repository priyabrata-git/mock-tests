import sys

EDITS = []
EDITS.append((
"""          blur: (typeof s.blur === "number" && isFinite(s.blur)) ? s.blur : 55,
          transparency: (typeof s.transparency === "number" && isFinite(s.transparency)) ? s.transparency : 30,""",
"""          /* FIXED look (his instruction, 2026-11-17): the exact values from
             his tuned screenshot are baked in for every user. The Appearance
             sliders are removed, so stored per-user values are ignored. */
          blur: 9,
          transparency: 100,"""))
EDITS.append((
"""          panelBlur: (typeof s.panelBlur === "number" && isFinite(s.panelBlur)) ? s.panelBlur : 96,
          panelTransparency: (typeof s.panelTransparency === "number" && isFinite(s.panelTransparency)) ? s.panelTransparency : 88,""",
"""          panelBlur: 100,
          panelTransparency: 49,"""))
EDITS.append((
"""            (isInstalledApp() ? '' : '<button type="button" class="menu-signout" data-action="install-app">Install app</button>') +
""",
""""""))

NOTE_LINE = """          '<p class="meta" style="margin:0.5rem 0 0">The glass look is fixed for everyone \\u2014 only the theme can be changed.</p>' +
"""

for path in sys.argv[1:]:
    src = open(path, encoding='utf-8').read()
    for old, new in EDITS:
        n = src.count(old)
        assert n == 1, f'edit anchor count {n} in {path}: {old[:70]!r}'
        src = src.replace(old, new)
    # Line surgery: delete the four slider rows + Panels block in appearanceHtml
    lines = src.split('\n')
    start = next(i for i, l in enumerate(lines) if '<label for="glass-blur">' in l)
    end = next(i for i, l in enumerate(lines) if 'aria-label="Panel transparency, 0 to 100"' in l)
    removed = lines[start:end + 1]
    assert len(removed) == 10, f'expected 10 lines removed, got {len(removed)}'
    lines[start:end + 1] = [NOTE_LINE.rstrip('\n')]
    src = '\n'.join(lines)
    open(path, 'w', encoding='utf-8').write(src)
    print('patched', path)
