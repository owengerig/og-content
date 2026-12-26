# og-content

Live content for every OG Software app: avatars, emotes, the gold rules, store prices and the victory / defeat /
credits headlines. Apps download it at startup, so changes here reach players **without a new app build**.
This repository is public on purpose: released apps read it from the **`v1` branch**,
`https://raw.githubusercontent.com/owengerig/og-content/v1/`. Never put anything private here.

**Release:** [Checklist for Release](https://github.com/owengerig/OG-Spec/blob/main/docs/RELEASE-CHECKLIST.md): everything an app needs before it goes to the stores.

**Third-party content and services:** [`THIRD-PARTY.md`](THIRD-PARTY.md): the assets, libraries, APIs, services and tools this uses, with their licences.

**`main` is where changes are made; `v1` is what players get.** Nothing on `main` reaches players until it is
merged into `v1` (see "Building and releasing" below).

Apps never wait for it: they show their built-in copy first and apply downloaded content in the background.
If a phone is offline, nothing breaks.

## What's here

| File | What it controls | Used by |
|---|---|---|
| `versions.json` | The version of every manifest below. The one file apps fetch on every launch; when it matches what they already have, they stop and download nothing else. Written by the workflow: don't edit. | all apps |
| `manifest.json` | The **shared** content's version and a hash of every shared file (everything outside `games/`). | all apps |
| `cosmetics.json` | **Universal** cosmetics: every avatar and emote, its name, rarity and image. `rarity: "default"` = free for everyone; `common` / `rare` / `epic` / `mythic` = sold in every app's store. | all apps |
| `avatars/*.png` | Avatar images, 256×256, round, transparent corners | all apps |
| `emotes/*.png` | Emote images, 256×256, transparent | all apps |
| `economy.json` | The gold formula, the challenge (difficulty, position, gear, retries: weights 7 / 5 / 5 / 5; enemy strength; offline gold 0.5× to 1.5×) and store prices (100 gold per active minute, 15-minute cap, loss 0.5×, online 2×; prices in game finishes: common 0.25, rare 0.5, epic 1, mythic 2, LIMITED TIME 10, or the flat 2,000 / 4,000 / 8,000 / 16,000 / 100,000 until a game sets `fullGameMinutes` in its store.json). OG-SPEC DIFF, GOLD, STORE-6. | games |
| `themes.json` | **Monthly color themes**: four colors per month (`primary`, `secondary`, `frame`, `ambient`) plus a `default`. Every app picks the month from the device date. Preview: `docs/themes-preview.png` | all apps |
| `switches.json` | **Off switches** for third-party services, read when an app starts. `"off": ["match"]` stops online play in every app; `"apps": {"nato-squad": ["match"]}` in one. Sent to players by **Release content**, like everything here. How it works: the OG Core's `docs/SERVICES.md` | apps on OG Services |
| `headlines.json` | Random headlines on the victory screen (`wins`), defeat screen (`losses`) and credits screen (`credits`) | games |
| `games/<game>/manifest.json` | That game's **own version** and a hash of each of its files | that game only |
| `games/<game>/store.json` | **Game-specific** store items (2D Clash gear, NATO Squad planes and add-ons, Card Combat packs, OG Mini Golf eras): rarity (which sets the price), optional `price` override, optional `hidden`. `fullGameMinutes`: how long the whole game takes, which sets every item's price (OG-SPEC STORE-6) | that game only |
| `games/<game>/sets/*.json` | **Item sets**: every item a game has (2D Clash weapons, armor and relics; NATO Squad planes and add-ons), each with a fixed rarity, stats and look. Nothing is randomly generated: loot and the store only pick among these. See "Item sets" below. | that game only |
| `games/<game>/floaters/*.png` | That game's white menu-background shape (cube, jet, card, map, golf ball, book), tinted by the app | that game only |

Game folders: `2d-clash`, `nato-squad`, `card-combat`, `borderline`, `pintally`, `storyhub`, `bumblore`, `og-games`,
`og-mini-golf`, `tiki-bee` (each app's `gameId`).
An app only ever downloads the shared files and its own game folder; anything that only one game uses belongs in
that game's folder. A new game needs just a new folder (with at least a `store.json`).

OG Games also has `games/og-games/poser.json` (Poser's word categories) and `games/og-games/poser-clues.json` (about
35,000 everyday words a Poser clue can be when players are apart: they pick one, never type it). The clue list is built
by OG-Games' `tools/words/build.py` from ENABLE (public domain), ranked with wordfreq (Robyn Speer, CC BY-SA 4.0, so
this file is CC BY-SA 4.0 too), with offensive, crude and insulting words taken out. Remove a word by deleting it here.

`games/og-games/async.json` is the **kill switch** for OG Games' async online play (chess and WORD TILES over days):
`{"off": true, "message": "..."}` pauses every online move and new game within a minute of **Release content**
(the server reads `v1`), showing the message; `"off": false` turns it back on. Blocking, reporting and deleting data
keep working.

`games/borderline/online.json` is the same kind of kill switch for Borderline's server: `{"off": true, "message": "..."}`
pauses every call to it after **Release content**, and `"off": false` turns it back on. Deleting your data keeps working.

## How apps download it

1. Fetch `versions.json` (a few hundred bytes). If the shared version and this game's version match the copies
   cached on the device, stop: nothing else is downloaded.
2. Otherwise fetch only the manifest whose version changed (`manifest.json` and/or `games/<game>/manifest.json`).
3. Download only the files in it whose hash changed, and cache them.

A failed download keeps the old cached manifest, so it's retried next launch. Offline, the cached (or built-in) copy
is used.

## Making changes

- **Add an avatar or emote**: add the PNG under `avatars/` or `emotes/` and an entry in `cosmetics.json`
  (`id`, `name`, `rarity`, `file`). It appears in every app's profile picker (free) or store (paid).
- **Change prices or gold**: edit `economy.json`.
- **Price, rename or hide a game's item**: edit `games/<game>/store.json`.
- Push to `main`. The **Build manifest** workflow updates the manifests and `versions.json`, bumping the patch version
  of each manifest whose files changed (1.0.3 → 1.0.4). A change in `games/card-combat/` bumps only Card Combat's
  version. For a bigger change, set `"version"` in that manifest yourself (e.g. `1.1.0`) and commit; later changes
  count up from it. (You can also run `python3 tools/build_manifest.py` yourself before pushing.)
- Then send it to players: see "Building and releasing".
- Removing an avatar someone already uses: players who picked it fall back to the first free avatar, so prefer
  changing its rarity over deleting it.

## Building and releasing

| Branch / tag | What it is |
|---|---|
| `main` | Where content is changed. Players never read it. |
| `v1` (protected) | What released apps read (`.../og-content/v1/`). Never force-pushed or deleted. |
| `v1.0.0`, … (tags) | What `v1` held at a release, named after the shared content version (`versions.json`). Never deleted. |
| `v2` | Only if the JSON format ever changes in a way older apps can't read: newer apps then read `v2`, older ones keep `v1`. |

**Send changes to players:** Actions → **Release content** → Run workflow. It fast-forwards `v1` to `main` (only
commits already on `main`, so it never loses anything) and players get the changes on their next launch. Or by hand:
`git push origin main:v1`. Nothing else is needed: no app build.

The kit (`OGKitConfig.contentBaseUrl`) and the OG Core (`tokens.ts`, `OGCore.kt`, `OGCore.swift`) point at `v1`.
Each app also ships a built-in copy, used until the first download and when offline. The full picture of branches,
tags and app releases is in the kit's `docs/RELEASING.md` (project-default-unity).

## Item sets

Items come in themed sets, released over time (2D Clash: `paleolithic`, `copper-age`; NATO Squad: `world-war-2`,
`modern-era`; Card Combat: `zero`). Each set is one file, `games/<game>/sets/<set-id>.json`:

- `id` (the file name), `name`, `order` (release order) and when it unlocks: `minLevel` (2D Clash cube level) or
  `minMission` (NATO Squad mission index, 0 = first).
- `items`: each has an `id` (lowercase-hyphens, **never renamed or reused**: players' inventories store it),
  `name`, `rarity` (common / rare / epic / mythic: decides its quality, stats and price) and fixed stats and look.
- 2D Clash items: `category` weapon / armor / relic, `base` (the shape the game draws: StoneAxe, FlintSpear,
  CopperHalberd, ChestArmor, Pilos, Circlet, Figurine, ...), `material` for armor (cloth / hide / fur), `color`
  (+ optional `accent` for handles), `stats` (health, strength, agility, defense, crit) and an optional `element`
  (fire / ice / poison, level 1-4; mythic items always have one).
- NATO Squad: `models` holds each plane's side-view drawing (shapes in 0..1 coordinates, colored by the plane's
  body / accent), so a new plane needs no app update. Planes: `model`, `gun` (spread / stream / forwardAndDown),
  `stats` (damage, fireInterval, hull, speed, regen), `colors`. Add-ons: `slot` + `kind` (gun: firepower;
  payload: bombs, missiles; support: drone, warthog) with `stats` (damage, fireRate, crit, in %) and/or a `weapon`
  (damage, interval, count).

- OG Games: one item per slot (`board`, `pieces`, `cardback`, `table`) with two colors `a` and `b`. `"limited": true`
  is the year-round LIMITED TIME set (DIAMOND). A **seasonal set** has `"season"` (and `"limited": true`, so app builds from before seasons keep it out of the stock): `summer`, `halloween` or
  `christmas`; two per season (BEACH and TROPICAL, HAUNTED and PUMPKIN, CANDY CANE and GINGERBREAD), sold only on the
  store's LIMITED TIME card in June, October and December, never in the stock or loot; once bought they stay.
  A **living pieces set** (DINOSAURS, KINGDOM VS HORDE, PIRATES VS SKELETONS) has only `pieces`, with a `model` that
  starts with `living:`. The seasonal HAUNTED and GINGERBREAD are whole style sets whose pieces are living pieces.
- Card Combat: `cards` (`games/card-combat/sets/zero.json` is Set Zero) with color, type, cost, attack / health /
  armor, keywords, target and `effects` built from the effect ids the game knows (a new effect needs an app update),
  plus the set's booster `pack`. A downloaded set is used from the next launch.

Loot picks the rarity first (og-content `economy.json`: normal enemies mostly common, bosses rare, final bosses epic
with a tiny mythic chance), then one item of that rarity from the sets the player has reached. The store sells
every item of those sets at its rarity's price.

`python3 tools/check_sets.py` checks every set (unique ids, rarities, shapes the game can draw, stats, colors); the
**Build manifest** workflow runs it on every push.

## Stickers and tattoos (one-use cosmetics)

Bought in a game's store, applied once to one plane or cube, then used up. A plane or cube has one at a time
(applying another replaces it).

- `games/nato-squad/stickers.json`: one big decal per plane. `anchor` = nose, tail, body or all (each plane model in
  the sets defines where those are), `shapes` in the anchor box's 0..1 space, clipped to the plane's outline.
- `games/nato-squad/enemy-stickers.json`: the enemy insignia, one per era (`era`: WorldWar1, WorldWar2, Modern),
  worn by every enemy aircraft of that era and never sold to players. `shapes` in the decal's own 0..1 space (y up).
- `games/2d-clash/tattoos.json`: drawn on the side of a cube's face. `shapes`: tri / circle / rect with centre,
  size, rotation and `ink` (black) or a color.

Each has an `id` (sticker-... / tattoo-..., never renamed), `name`, `rarity` (sets the price) and `desc`.

## Color themes

Each month has four colors, stored as `#RRGGBB` hex, the one format Unity, Android, iOS, web, PC and Xbox all read.
Every color also has an `id` (lowercase, hyphens) and a display `name`.

| Role | Used for |
|---|---|
| `primary` | main menu buttons other than PLAY, the selected tab, popup header bars |
| `secondary` | the STORE button, round buttons, carousel arrows, unselected tabs |
| `frame` | outlines of panels, cards, boxes and popups |
| `ambient` | a subtle tint over every menu background, the horizon glow, floating shapes, sparkles |

Never themed: rarity colors. Confirm (green), back (red) and currency (gold) buttons keep their meaning, but a theme's
button set may give each a seasonal shade (below).
Text color is never stored: apps pick white or dark ink for each surface, whichever contrasts more.

**Each app's own default theme** (`apps` in `themes.json`): used when the player turns **Monthly color themes** off
in Settings, and as the fallback when a month fails the checks. PinTally's is green (Pine Green, Sage, Spring Green,
Fairway Green); 2D Clash keeps the candy purple and blue. Checked by the same rules as the months.

**Changing a month**: edit its names / hex values in `themes.json`, then run `python3 tools/themes.py assign`. It
picks which color takes which role and checks:
- text on buttons reaches 4.5:1; buttons stand out from the dark panels (1.6:1) and from each other;
- buttons don't look like the PLAY green, back red or currency gold, also for protan, deutan and tritan color
  blindness;
- outlines reach 3:1 against the panel.

If a month can't pass, it says why; nudge the shade (keep the name; an `adjustedFrom` field remembers the original).
`python3 tools/themes.py preview docs/themes-preview.png` redraws the preview. The **Build manifest** workflow runs the
check on every push, and the apps run it again before using a theme, falling back to `default` if it fails.

### Button sets (OG-SPEC THEME-10 to THEME-16)

Any theme (`default`, a month, an app) may add an optional `buttons` object; every field in it is optional and a
missing one comes from the app's theme, then `default`, then the OG Core's `shared/tokens.json`. Apps give every button
a **role** and paint it from the current set, so a season restyles every button with data alone (no app build).

```json
"buttons": {
  "colors": { "confirm": "#2E9E46", "back": "#C8102E", "currency": "#F2B01E",
              "primary": "#B3202E", "secondary": "#1F6F43", "disabled": "#4A465E" },
  "style": "Glass",
  "finish": "frost",
  "shape": { "cornerRadius": 30, "outline": 3, "shadow": 7, "shine": true },
  "decoration": "holly"
}
```

- **colors**, one per role: `confirm`, `back`, `currency`, `primary`, `secondary`, `disabled`. primary and secondary
  default to the theme's own primary and secondary.
- **style**: `Colored`, `Outlined`, `Glass`, or `skin:<id>` (an art skin). The player's Button style setting wins
  unless it's Automatic.
- **finish**: `none`, `dimples`, `frost`, `sparkle`. **decoration** (on the button's top edge or corner, never over the
  label): `none`, `snow-cap`, `cobweb`, `holly`, `petals`, `leaves`, `hearts`, `eggs`, `sun`, `stars`.

`tools/themes.py check` also checks every button set: confirm stays green (hue 85–160), back stays red (340–15) and
currency stays gold (35–55), each at least 45% saturated; every role's text reaches 4.5:1 and stands out from the panel;
primary and secondary don't look like the set's confirm, back or currency (also with color blindness); disabled doesn't
look like an active role. An unknown style, finish or decoration only warns (apps skip what they can't draw, so a new
look can ship before every app draws it). Tests: `python3 -m pytest tools`.

The sets so far. The style is left out on purpose, so each app keeps its own:

| Months | Set |
|---|---|
| January, February | `frost` finish, `snow-cap` decoration |
| March, April, May | `petals` decoration |
| October | `cobweb` decoration |
| December | pine green confirm, deep red back, `holly` decoration |

An app made before button sets skips `buttons` and keeps the month's four colors and the usual green, red and gold.
**Before a Release content that first brings sets**, the kit and the OG Core that draw them are released, and so is
every app that keeps its own button style and has to switch the theme's off (see the pull request that added the sets).

## Versions

Every app's Settings → VERSIONS lists `Content <shared version>` and `Game content <game version>`, e.g.
`1.0.0` and `1.0.3`: the versions in `manifest.json` and `games/<game>/manifest.json` (both restarted at 1.0.0 in
December 2026; apps only check that the version changed, not that it went up).

## Open items

Open items are this repo's [GitHub issues](https://github.com/owengerig/og-content/issues), not a list here (rule 5 in `CLAUDE.md`). Label `next-release`: left
for a later release; label `note`: something to remember, not a task. Items for several repos have a
[main issue in OG-Spec](https://github.com/owengerig/OG-Spec/issues?q=is%3Aissue+is%3Aopen+label%3Aparent)
with a sub-issue in each repo.
