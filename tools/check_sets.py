#!/usr/bin/env python3
"""Checks every item set in games/<game>/sets/*.json before it reaches players (run by the Build manifest workflow).

Every set: id (matches the file name), name, order, items. Every item: a unique id (across all of a game's sets;
ids are saved in players' inventories, so never rename or reuse one), a name, a rarity (common, rare, epic,
mythic) and #RRGGBB colors. Then the game's own rules:

  2d-clash     category weapon / armor / relic, a base the game can draw (BASES below: every 2D Clash ItemType a
               set can use; the Iron Age and Golden Age types need the app build that added those eras), stats,
               armor material (cloth, hide, fur, or the metals bronze, steel / iron, silver, gold),
               mythic items are elemental (fire / ice / poison, level 1-4)
  card-combat  cards: color, type, cost, attack / health / armor, keywords, target and effects the game knows
  nato-squad   category plane (model drawn from the set's "models": shapes {op, c, ...} in 0..1, gun pattern,
               stats) or addon (slot + kind,
               stats and/or weapon)
  og-games     one item per slot (board, pieces, cardback, table) with colors a and b; a seasonal set has
               "season" summer / halloween / christmas (sold only on the LIMITED TIME card in its season);
               a living pieces set (model "living:...") has only its pieces, unless
               it's seasonal: then it's a whole style set

  python3 tools/check_sets.py
"""
import json, os, re, sys

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
RARITIES = {"common", "rare", "epic", "mythic"}
HEX = re.compile(r"^#[0-9A-F]{6}$")

CLASH_BASES = {
    "weapon": {"StoneAxe", "StoneClub", "FlintSpear", "FlintKnife", "CopperAxe", "CopperDagger", "CopperMace",
               "CopperHalberd", "CopperSpear", "IronAxe", "IronSpear", "Dagger",
               "Gladius", "ArmingSword", "Longsword", "Zweihander", "Greatsword", "Rapier", "Sabre", "Cutlass",
               "Claymore", "Katana", "Wakizashi", "Tanto", "Jian", "Dao", "Talwar", "Shamshir", "Kilij", "Khopesh"},
    "armor": {"ChestArmor", "GreatHelm", "Bascinet", "Sallet", "Barbute", "Armet", "CloseHelm", "KettleHat", "NasalHelm",
              "Spangenhelm", "Cervelliere", "Coif", "Burgonet", "Morion", "Cabasset", "LobsterTailedPot", "Zischagge",
              "Secrete", "Pickelhaube", "CorinthianHelmet", "ChalcidianHelmet", "AtticHelmet", "BoeotianHelmet",
              "PhrygianHelmet", "Pilos", "Galea", "Montefortino", "Coolus", "ImperialGallic", "Gjermundbu",
              "SuttonHooHelmet", "VendelHelmet", "Kabuto", "Jingasa", "Hachigane", "KulahKhud", "TurbanHelmet"},
    "relic": {"Circlet", "RoyalCrown", "SpikedCrown", "ImperialCrown", "Tome", "Grimoire", "Codex", "Spellbook",
              "Figurine", "CaveTablet", "BoneFlute", "Amulet", "Idol", "CopperIngot", "Totem",
              "IronBar", "Torc", "GoldNugget", "Collar", "SunDisc"},
}
CLASH_MATERIALS = {"cloth", "hide", "fur", "bronze", "steel", "iron", "silver", "gold"}
CLASH_STATS = {"health", "strength", "agility", "defense", "crit"}
ELEMENTS = {"fire", "ice", "poison"}

CARD_COLORS = {"red", "navy", "green", "white"}
CARD_TYPES = {"minion", "spell", "armor", "weapon", "enchant", "relic"}
CARD_KEYWORDS = {"haste", "vigilant", "lifesteal", "elusive", "toxic", "overrun", "bulwark"}
CARD_TRIGGERS = {"onplay", "startofturn", "endofturn", "ondeath", "onattack", "static"}
CARD_SCOPES = {"target", "self", "opponent", "thiscard", "allenemyminions", "allfriendlyminions", "allminions",
               "bothplayers", "allotherminions"}
CARD_TARGETS = {"none", "anycharacter", "enemycharacter", "friendlycharacter", "anyminion", "enemyminion",
                "friendlyminion", "anyminionorcharacter", "enemyminionorcharacter"}
CARD_SLOTS = {"none", "head", "chest", "legs", "shield"}
# effect ids the game knows (Rules/Effects.cs); a new effect needs an app update first
CARD_EFFECTS = {"damage", "heal", "draw", "extra_draw", "mill", "discard_hand", "buff", "stats", "keyword", "destroy",
                "summon", "time_shift", "energy", "freeze", "bounce", "barrier", "drain", "ready", "char_attack",
                "weapon_buff", "shatter"}

NATO_GUNS = {"spread", "stream", "forwardAndDown"}
NATO_PLANE_STATS = {"damage", "fireInterval", "hull", "speed", "regen"}
# add-on kind -> its slot (NATO Squad's Battle.cs / ItemSets.cs handle each one)
NATO_KINDS = {"firepower": "gun", "raillance": "gun",
              "bombs": "payload", "missiles": "payload", "napalm": "payload", "nuke": "payload",
              "drone": "support", "warthog": "support", "escort": "support", "gunner": "support", "torpedo": "support",
              "bats": "support", "shield": "support", "swarm": "support"}
NATO_ADDON_STATS = {"damage", "fireRate", "crit", "armor"}
# kinds whose effect isn't a per-shot hit (the nuke clears the screen, the shield makes you invulnerable)
NATO_NO_SHOT_DAMAGE = {"nuke", "shield"}

OGG_SLOTS = {"board", "pieces", "cardback", "table"}
OGG_BOARDS = {"walnut", "marble", "foliage", "rings", "circuit", "scales", "damask", "lava", "sun", "facets",   # painted squares: og-games Rules/Boards/BoardPaint.cs
              "stripes", "plaid", "stars", "dots", "waves", "webs", "snowflakes", "leaves", "diamonds", "rosette", "grid"}   # faint, one gray
OGG_SEASONS = {"summer", "halloween", "christmas"}
# og-games Resources/OGGames/ChessSets/<model>; an app from before a model shows the classic pieces in the colors a and b
OGG_CHESS_MODELS = {"bauhaus", "deco", "egypt", "scifi",
                    "ocean", "garden", "lava", "royal", "diamond", "beach", "tropical", "pumpkin", "candy-cane"}
OGG_LIVING_MODELS = {"living:dinosaurs", "living:kingdom", "living:pirates",
                     "living:monsters", "living:frosty"}   # the last two: HAUNTED and GINGERBREAD; og-games Resources/OGGames/Living


def check_ogg_set(s, err):
    """OG Games: a style set has one item per slot; a LIVING PIECES set has only its pieces, unless it's seasonal."""
    items = s.get("items", [])
    if "season" in s and s["season"] not in OGG_SEASONS:
        err(f"season must be one of {sorted(OGG_SEASONS)}")
    living = any(str(it.get("model", "")).startswith("living:") for it in items)
    need = ["pieces"] if living and "season" not in s else sorted(OGG_SLOTS)
    slots = sorted(it.get("slot", "?") for it in items)
    if slots != need:
        err(f"needs exactly one item per slot {need} (has {slots})")
    for it in items:
        for c in ("a", "b"):
            if not HEX.match(str(it.get(c, ""))):
                err(f"color {c} must be #RRGGBB (uppercase)", it.get("id", "?"))
        if it.get("slot") == "board" and "pattern" in it and it["pattern"] not in OGG_BOARDS:
            err(f"a board's pattern must be one of {sorted(OGG_BOARDS)}", it.get("id", "?"))
        if "model" in it and (it.get("slot") != "pieces" or it["model"] not in OGG_CHESS_MODELS | OGG_LIVING_MODELS):
            err(f"model is only for pieces and must be one of {sorted(OGG_CHESS_MODELS | OGG_LIVING_MODELS)}", it.get("id", "?"))


def check_clash(it, err):
    cat = it.get("category")
    if cat not in CLASH_BASES:
        return err(f"category must be weapon, armor or relic (got {cat!r})")
    if it.get("base") not in CLASH_BASES[cat]:
        err(f"base {it.get('base')!r} can't be drawn as a {cat}; use one of {sorted(CLASH_BASES[cat])}")
    if cat == "armor" and it.get("material") not in CLASH_MATERIALS:
        err(f"armor needs material {sorted(CLASH_MATERIALS)}")
    for c in ("color", "accent"):
        if c in it and not HEX.match(str(it[c])):
            err(f"{c} must be #RRGGBB (uppercase)")
    if "color" not in it:
        err("needs a color")
    stats = it.get("stats", {})
    if not stats or set(stats) - CLASH_STATS or any(not isinstance(v, (int, float)) or v < 0 for v in stats.values()):
        err(f"stats must be non-negative numbers from {sorted(CLASH_STATS)}")
    el = it.get("element", "none")
    if el != "none":
        if el not in ELEMENTS:
            err(f"element must be none, fire, ice or poison")
        if not 1 <= it.get("elementLevel", 0) <= 4:
            err("elementLevel must be 1-4")
    if it.get("rarity") == "mythic" and el == "none":
        err("mythic items are always elemental")


def check_card(c, err, all_ids):
    low = lambda v: str(v or "").lower()
    if low(c.get("color")) not in CARD_COLORS:
        err("color must be Red, Navy, Green or White")
    t = low(c.get("type"))
    if t not in CARD_TYPES:
        err("type must be Minion, Spell, Armor, Weapon, Enchant or Relic")
    if not isinstance(c.get("cost"), int) or c["cost"] < 0:
        err("cost must be a whole number")
    if t == "minion" and (c.get("health", 0) < 1 or c.get("attack", -1) < 0):
        err("a minion needs attack and health")
    if "keywords" in c and any(k.strip().lower() not in CARD_KEYWORDS for k in c["keywords"].split(",")):
        err(f"keywords must be from {sorted(CARD_KEYWORDS)}")
    if "target" in c and low(c["target"]) not in CARD_TARGETS:
        err("unknown target")
    if "slot" in c and low(c["slot"]) not in CARD_SLOTS:
        err("unknown armor slot")
    for e in c.get("effects", []):
        if e.get("effect") not in CARD_EFFECTS:
            err(f"unknown effect {e.get('effect')!r} (the game only knows {sorted(CARD_EFFECTS)})")
        if low(e.get("trigger")) not in CARD_TRIGGERS or low(e.get("scope")) not in CARD_SCOPES:
            err(f"effect {e.get('effect')}: bad trigger or scope")
        if e.get("effect") == "summon" and e.get("param") not in all_ids:
            err(f"summons {e.get('param')!r}, which isn't a card")


def check_nato(it, err, models):
    cat = it.get("category")
    if cat == "plane":
        if it.get("model") not in models:
            err(f"model {it.get('model')!r} isn't in this set's models")
        if it.get("gun") not in NATO_GUNS:
            err(f"gun must be one of {sorted(NATO_GUNS)}")
        st = dict(it.get("stats", {}))
        stealth = st.pop("stealth", 0)   # optional: Modern Era jets only (World War II planes have none)
        if set(st) != NATO_PLANE_STATS or any(not isinstance(v, (int, float)) or v <= 0 for v in st.values()):
            err(f"plane stats must be positive numbers for exactly {sorted(NATO_PLANE_STATS)} (plus an optional stealth)")
        if not isinstance(stealth, (int, float)) or not 0 <= stealth <= 50:
            err("stealth must be a percent from 0 to 50")
        cols = it.get("colors", {})
        if not all(HEX.match(str(cols.get(k, ""))) for k in ("body", "accent")):
            err("colors.body and colors.accent must be #RRGGBB")
    elif cat == "addon":
        kind = it.get("kind")
        if kind not in NATO_KINDS:
            return err(f"kind must be one of {sorted(NATO_KINDS)}")
        if it.get("slot") != NATO_KINDS[kind]:
            err(f"a {kind} add-on goes in the {NATO_KINDS[kind]} slot")
        st = it.get("stats", {})
        if set(st) - NATO_ADDON_STATS:
            err(f"add-on stats can only be {sorted(NATO_ADDON_STATS)}")
        w = it.get("weapon")
        if kind == "firepower" and not st:
            err("a firepower add-on needs stats")
        if kind != "firepower":
            if not w or w.get("interval", 0) <= 0 or (w.get("damage", 0) <= 0 and kind not in NATO_NO_SHOT_DAMAGE):
                err("needs weapon.damage and weapon.interval (> 0)")
            if kind in ("bombs", "missiles") and not 1 <= w.get("count", 0) <= 8:
                err("bombs and missiles need weapon.count 1-8")
        if not HEX.match(str(it.get("color", ""))):
            err("color must be #RRGGBB")
    else:
        err(f"category must be plane or addon (got {cat!r})")


def main():
    problems = []
    games = os.path.join(ROOT, "games")
    for game in sorted(os.listdir(games)):
        folder = os.path.join(games, game, "sets")
        if not os.path.isdir(folder):
            continue
        seen = {}
        for f in sorted(os.listdir(folder)):
            if not f.endswith(".json"):
                continue
            path = f"games/{game}/sets/{f}"
            try:
                s = json.load(open(os.path.join(folder, f), encoding="utf-8"))
            except Exception as e:
                problems.append(f"{path}: not valid JSON ({e})")
                continue
            def err(msg, item=None):
                problems.append(f"{path}{' ' + item if item else ''}: {msg}")
            if s.get("id") != f[:-5]:
                err(f"id must match the file name ({f[:-5]})")
            for k in ("name", "order", "cards" if game == "card-combat" else "items"):
                if k not in s:
                    err(f"missing {k}")
            models = {}
            for m in s.get("models", []):
                name = m.get("id", "?")
                models[name] = m
                if not isinstance(m.get("w"), int) or not isinstance(m.get("h"), int) or not m.get("ops"):
                    err(f"model {name} needs w, h and ops")
                for op in m.get("ops", []):
                    need = {"poly": ("pts",), "ellipse": ("x", "y", "rx", "ry"), "rect": ("x0", "y0", "x1", "y1"),
                            "line": ("x0", "y0", "x1", "y1", "t")}.get(op.get("op"))
                    if need is None or "c" not in op or any(k not in op for k in need):
                        err(f"model {name}: bad shape {op}")
            if game == "card-combat":
                ids = {c.get("id") for c in s.get("cards", [])}
                for c in s.get("cards", []):
                    cid = c.get("id", "?")
                    e = lambda msg, cid=cid: err(msg, cid)
                    if not re.match(r"^[a-z0-9_]+$", cid):
                        e("id must be lowercase letters, digits and underscores")
                    if cid in seen:
                        e(f"duplicate id (also in {seen[cid]})")
                    seen[cid] = f
                    if c.get("rarity") not in RARITIES:
                        e(f"rarity must be one of {sorted(RARITIES)}")
                    check_card(c, e, ids)
                continue
            if game == "og-games":
                check_ogg_set(s, err)
            for it in s.get("items", []):
                iid = it.get("id", "?")
                e = lambda msg, iid=iid: err(msg, iid)
                if not re.match(r"^[a-z0-9-]+$", iid):
                    e("id must be lowercase letters, digits and hyphens")
                if iid in seen:
                    e(f"duplicate id (also in {seen[iid]})")
                seen[iid] = f
                if not it.get("name"):
                    e("needs a name")
                if it.get("rarity") not in RARITIES:
                    e(f"rarity must be one of {sorted(RARITIES)}")
                if game == "2d-clash":
                    check_clash(it, e)
                elif game == "nato-squad":
                    check_nato(it, e, models)
        # one-use cosmetics: NATO Squad stickers, 2D Clash tattoos
        for fname, kind in (("stickers.json", "sticker"), ("tattoos.json", "tattoo")):
            fp = os.path.join(games, game, fname)
            if not os.path.exists(fp):
                continue
            path = f"games/{game}/{fname}"
            try:
                items = json.load(open(fp, encoding="utf-8")).get("items", [])
            except Exception as ex:
                problems.append(f"{path}: not valid JSON ({ex})")
                continue
            for it in items:
                iid = it.get("id", "?")
                def e(msg, iid=iid): problems.append(f"{path} {iid}: {msg}")
                if not re.match(rf"^{kind}-[a-z0-9-]+$", iid):
                    e(f"id must start with {kind}- (lowercase-hyphens)")
                if iid in seen:
                    e("duplicate id")
                seen[iid] = fname
                if it.get("rarity") not in RARITIES:
                    e(f"rarity must be one of {sorted(RARITIES)}")
                if not it.get("name") or not it.get("shapes"):
                    e("needs a name and shapes")
                for sh in it.get("shapes", []):
                    col = sh.get("c", "")
                    if kind == "sticker":
                        if it.get("anchor") not in ("nose", "tail", "body", "all"):
                            e("anchor must be nose, tail, body or all")
                        if col not in ("body", "accent") and not HEX.match(col):
                            e(f"color {col!r} must be #RRGGBB, body or accent")
                    else:
                        if sh.get("s") not in ("tri", "circle", "rect") or any(k not in sh for k in ("x", "y", "w", "h")):
                            e(f"bad shape {sh}")
                        if col != "ink" and not HEX.match(col):
                            e(f"color {col!r} must be ink or #RRGGBB")
        print(f"{game}: {len(seen)} items checked")
    if problems:
        print("\n".join(problems))
        sys.exit(1)
    print("all item sets OK")


if __name__ == "__main__":
    main()
