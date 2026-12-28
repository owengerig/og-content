"""Tests for tools/check_sets.py's OG Games rules. Run: python3 -m pytest tools"""
import glob, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_sets  # noqa: E402


def item(slot, **more):
    return dict({"id": "x-" + slot, "slot": slot, "a": "#FFFFFF", "b": "#000000"}, **more)


def problems(items, **more):
    found = []
    check_sets.check_ogg_set(dict({"items": items}, **more), lambda msg, item_id=None: found.append(msg))
    return found


def test_every_set_in_the_repo_passes():
    files = glob.glob(os.path.join(check_sets.ROOT, "games", "og-games", "sets", "*.json"))
    assert files
    for f in files:
        s = json.load(open(f, encoding="utf-8"))
        assert problems(s["items"], **{k: v for k, v in s.items() if k != "items"}) == [], f


def test_a_living_set_has_only_its_pieces():
    assert problems([item("pieces", model="living:dinosaurs")]) == []
    assert problems([item("pieces", model="living:dinosaurs"), item("board")])


def test_a_style_set_still_needs_every_slot():
    assert problems([item(s) for s in sorted(check_sets.OGG_SLOTS)]) == []
    assert problems([item("pieces")])
    assert problems([item("pieces", model="deco")])


def test_a_board_pattern_the_app_lacks_is_refused():
    rest = [item(s) for s in ("cardback", "pieces", "table")]
    assert problems(rest + [item("board", pattern="lava")]) == []
    assert problems(rest + [item("board", pattern="lego")])


def test_a_model_the_app_lacks_is_refused():
    assert problems([item("pieces", model="living:robots")])


def test_nine_sets_have_their_own_pieces():
    for name in ("ocean", "garden", "lava", "royal", "diamond", "beach", "tropical", "pumpkin", "candy-cane"):
        with open(os.path.join(check_sets.ROOT, "games", "og-games", "sets", name + ".json"), encoding="utf-8") as f:
            pieces = [i for i in json.load(f)["items"] if i["slot"] == "pieces"]
        assert [i.get("model") for i in pieces] == [name]
