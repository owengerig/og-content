"""Tests for tools/themes.py button sets (OG-SPEC THEME-10 to THEME-16). Run: python3 -m pytest tools"""
import json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import themes  # noqa: E402

DATA = json.load(open(themes.PATH))
DECEMBER = next(m for m in DATA["months"] if m["month"] == "12")
DEC = {k: v for k, v in DECEMBER.items() if k != "buttons"}   # the tests below give it a set of their own


def with_buttons(t, b):
    return dict(t, buttons=b)


def errors(t):
    return [p for p in themes.button_problems(t, DATA["default"]) if not p.startswith("warning:")]


def test_current_themes_pass():
    assert themes.check(DATA)


def test_no_button_set_is_fine():
    assert themes.button_problems(DEC, DATA["default"]) == []


def test_seasonal_shades_keep_meaning():
    t = with_buttons(DEC, {"colors": {"confirm": "#2E9E46", "back": "#C8102E", "currency": "#F2B01E"},
                           "style": "Glass", "finish": "frost", "decoration": "holly"})
    assert errors(t) == []


def test_confirm_that_is_not_green_is_rejected():
    t = with_buttons(DEC, {"colors": {"confirm": "#2F6FE8"}})
    assert any("confirm" in p and "meaning" in p for p in errors(t))


def test_back_that_is_orange_is_rejected():
    t = with_buttons(DEC, {"colors": {"back": "#FF8A1F"}})
    assert any("back" in p and "meaning" in p for p in errors(t))


def test_grey_currency_is_rejected():
    t = with_buttons(DEC, {"colors": {"currency": "#B5AE9A"}})
    assert any("currency" in p for p in errors(t))


def test_unknown_role_and_bad_hex_are_rejected():
    assert any("unknown role" in p for p in errors(with_buttons(DEC, {"colors": {"play": "#43C53A"}})))
    assert any("uppercase" in p for p in errors(with_buttons(DEC, {"colors": {"confirm": "#43c53a"}})))


def test_unknown_style_only_warns():
    out = themes.button_problems(with_buttons(DEC, {"style": "Neon"}), DATA["default"])
    assert out and all(p.startswith("warning:") for p in out)


def test_disabled_like_an_active_role_is_rejected():
    t = with_buttons(DEC, {"colors": {"disabled": "#45C33C"}})
    assert any("disabled" in p for p in errors(t))


def test_primary_like_the_seasonal_confirm_is_rejected():
    t = with_buttons(DEC, {"colors": {"confirm": "#43C53A", "primary": "#46C83D"}})
    assert any("primary" in p and "confirm" in p for p in errors(t))


def test_the_defaults_primary_does_not_replace_a_months_own():
    default = with_buttons(DATA["default"], {"colors": {"primary": "#8A35C4", "confirm": "#2E9E46"}})
    c = themes.button_colors(DEC, default)
    assert c["primary"] == DEC["primary"]["hex"]
    assert c["confirm"] == "#2E9E46"


def test_gaps_come_from_the_app_before_the_default():
    app = with_buttons(DATA["apps"][0], {"colors": {"back": "#C8102E"}})
    default = with_buttons(DATA["default"], {"colors": {"back": "#D62F3A", "currency": "#F2B01E"}})
    c = themes.button_colors(DEC, app, default)
    assert (c["back"], c["currency"], c["primary"]) == ("#C8102E", "#F2B01E", DEC["primary"]["hex"])


def test_a_month_is_checked_with_every_apps_buttons():
    # fine with the default theme, but this app's disabled looks like the month's primary
    month = with_buttons(DEC, {"colors": {"primary": "#2F6FE8"}})
    app = with_buttons(DATA["apps"][0], {"colors": {"disabled": "#2F70E6"}})
    assert errors(month) == []
    assert not themes.check(dict(DATA, months=[month], apps=[app]))


def test_seasonal_sets():
    """The seasons' decorations, and no style: each app keeps its own."""
    sets = {m["month"]: m.get("buttons") for m in DATA["months"]}
    want = {"12": "holly", "01": "snow-cap", "02": "snow-cap", "03": "petals", "04": "petals", "05": "petals", "10": "cobweb"}
    assert {k: b.get("decoration") for k, b in sets.items() if b} == want
    assert all("style" not in b for b in sets.values() if b)


def test_every_set_passes_with_every_app():
    """No warnings either: every published look is one the apps can draw."""
    for m in DATA["months"]:
        for a in DATA["apps"]:
            assert themes.button_problems(m, a, DATA["default"]) == [], (m["label"], a["app"])


def test_december_can_be_told_apart():
    c = themes.button_colors(DECEMBER, DATA["default"])
    for a, b in (("confirm", "back"), ("confirm", "primary"), ("back", "primary"), ("confirm", "secondary"), ("back", "secondary")):
        assert min(themes.de(c[a], c[b], v) for v in (None, *themes.CVD)) >= 12, (a, b)
