"""What a machine can see of docs/design-system.md."""
import re
from pathlib import Path

import pytest

TEMPLATES = Path(__file__).resolve().parents[1] / "app" / "templates"
PAGES = {p.relative_to(TEMPLATES).as_posix(): p.read_text(encoding="utf-8") for p in sorted(TEMPLATES.rglob("*.html"))}
ICONS = set(re.findall(r'^    "([\w-]+)": "M', PAGES["fragments/icon.html"], re.M))

# The rating stars are filled by halves, and the loading ring has two parts.
_OWN_SVG = {"fragments/icon.html": 1, "fragments/rating_control.html": 2, "intake.html": 2, "scan.html": 1}


def test_icons_come_from_the_shared_macro():
    drawn = {name: text.count("<svg") for name, text in PAGES.items() if "<svg" in text}
    assert drawn == _OWN_SVG, "use {{ icon('name') }} from fragments/icon.html"


def test_every_icon_name_exists():
    """A wrong name renders an empty icon and no error."""
    used = {(name, icon) for name, text in PAGES.items()
            for call in re.findall(r"\bicon\(([^()]*)", text)
            for icon in re.findall(r"""["']([a-z][a-z-]*)["'](?!\s*:)""", call)}
    assert used and {icon for _, icon in used} <= ICONS, sorted(u for u in used if u[1] not in ICONS)


def test_every_page_in_the_menu_has_an_icon():
    from app import nav
    assert {tab["icon"] for tab in nav.NAV_TABS} <= ICONS


@pytest.mark.parametrize("pattern, why", [
    (r"text-\[(?:\d|10)px\]", "text is at least 11 px"),
    (r"\buppercase\b[^\"]*\btracking-wide|\btracking-wide[^\"]*\buppercase\b", "labels are in sentence case"),
    (r"\btransition-all\b", "name what changes, such as transition-colors"),
])
def test_classes_the_design_system_leaves_out(pattern, why):
    found = [f"{name}:{text[:m.start()].count(chr(10)) + 1}" for name, text in PAGES.items()
             for m in re.finditer(pattern, text)]
    assert not found, f"{why}: {found}"


def test_the_main_button_has_three_sizes():
    """Store Mode, used with one hand, has a larger one."""
    size = re.compile(r"(?:px|py|text)-(?:\d[\d.]*|xs|sm|base|lg)$")
    sizes = {"px-4 py-2 text-sm", "px-3 py-2 text-xs", "px-4 py-2.5 text-sm"}
    found = {(name, " ".join(sorted(c for c in cls.split() if size.match(c)))) for name, text in PAGES.items()
             for cls in re.findall(r'class="([^"{]*\bbg-shelf-accent text-white\b[^"{]*)"', text)}
    odd = sorted((n, s) for n, s in found if s and s not in sizes and n != "store.html")
    assert not odd, f"docs/design-system.md, Building blocks: {odd}"
