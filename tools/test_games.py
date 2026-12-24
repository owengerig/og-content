"""Tests for the game folders (games/<gameId>/store.json, themes.json apps). Run: python3 -m pytest tools"""
import json, os

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
GAMES = sorted(g for g in os.listdir(os.path.join(ROOT, "games")) if os.path.isdir(os.path.join(ROOT, "games", g)))
ECONOMY = json.load(open(os.path.join(ROOT, "economy.json")))


def store(game):
    return json.load(open(os.path.join(ROOT, "games", game, "store.json")))


def price(rarity, minutes):
    """An item's price in game finishes (OG-SPEC STORE-6), as the apps work it out."""
    finish = ECONOMY["goldPerMinute"] * minutes
    step = ECONOMY["priceRound"]
    return max(step, int(finish * ECONOMY["finish" + rarity] / step + 0.5) * step)


def test_every_game_has_a_readable_store():
    for g in GAMES:
        s = store(g)
        assert set(s) <= {"_comment", "items", "fullGameMinutes"}, g
        assert s.get("fullGameMinutes", 1) > 0, g
        ids = [i["id"] for i in s["items"]]
        assert len(ids) == len(set(ids)), f"{g}: an id is listed twice"
        for i in s["items"]:
            assert set(i) <= {"id", "rarity", "price", "hidden"}, f"{g} {i['id']}"
            assert i.get("rarity", "common") in ("common", "rare", "epic", "mythic"), f"{g} {i['id']}"
            assert i.get("price", 1) > 0, f"{g} {i['id']}"


def test_every_theme_app_has_a_game_folder():
    apps = [a["app"] for a in json.load(open(os.path.join(ROOT, "themes.json")))["apps"]]
    assert len(apps) == len(set(apps)), "an app is listed twice"
    assert sorted(apps) == GAMES


def test_og_games_prices_in_game_finishes():
    """Ten matches of 8 minutes: the same item prices as the flat ones; only LIMITED TIME differs."""
    minutes = store("og-games")["fullGameMinutes"]
    assert minutes == ECONOMY["finishMatches"] * 8
    assert [price(r, minutes) for r in ("Common", "Rare", "Epic", "Mythic")] == [
        ECONOMY["price" + r] for r in ("Common", "Rare", "Epic", "Mythic")]
    assert price("Limited", minutes) == 80000


def test_og_mini_golf_eras_cost_what_the_game_has_built_in():
    prices = {i["id"]: i["price"] for i in store("og-mini-golf")["items"]}
    assert prices == {"era-modern": 50000, "era-christmas": 40000, "era-halloween": 40000, "era-summer": 40000}
