"""Tests for tools/themes.py button sets (OG-SPEC THEME-10 to THEME-16). Run: python3 -m pytest tools"""
import json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import themes  # noqa: E402

DATA = json.load(open(themes.PATH))
DEC = next(m for m in DATA["months"] if m["month"] == "12")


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
