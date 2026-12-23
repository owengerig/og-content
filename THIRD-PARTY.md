# og-content: third-party content and services

Everything og-content uses that someone else made or runs. Keep it up to date: when something new is added, add it here in the
same PR, and check its licence first (CLAUDE.md rule 11). This repo is public: only files whose
licence allows that may be here.

## Credits

- Emotes starting `wf-` (dragons and monsters) are from **WYRMFALL – Dragon & Monster Emotes** by iris (Game
  Paradise), used under its licence: fine in our games; the images must not be resold or shared as an asset pack.
- Avatars starting `hog-` (hedgehogs) are from the **avatares-erizo** pack, bought by OG Software for our games.
- Avatars starting `zed-` (zombies) are 48 of the 100 in the **[Zombie Pixel Avatars](https://mixelsai.itch.io/zombie-pixel-avatars)**
  pack (Zombie Mega-Pack) by Mixels.ai, put on a round background for our avatar frame. Licence (from the itch.io page):
  a free download must credit "Mixels.ai" in the project's credits or store page; a paid / donation download needs no
  credit and allows full commercial use. Every game's credits name Mixels.ai (OG-SPEC CRED-3), so either way is covered.
- `games/og-games/poser-clues.json` is built from **ENABLE** (public domain) and ranked with **wordfreq** by Robyn Speer
  (CC BY-SA 4.0), so the file is CC BY-SA 4.0 too.

## Libraries and packages

None: the scripts in `tools/` use only Python's standard library.

## APIs and online services

| Service (provider) | Used for | What it's sent | Where |
|---|---|---|---|
| **GitHub** raw file hosting (`raw.githubusercontent.com`) | Apps download this repo's `v1` branch from it | Nothing but the download request (GitHub sees the IP address) | README, "How apps download it" |

## What it can cost

What each service above can charge, checked Dec 22, 2026 against the providers' pricing pages.
Update it in the same PR when a service, a plan or a limit changes.

| Service | Can it bill us? | Free allowance | Past it | What stops a bill |
|---|---|---|---|---|
| GitHub raw file hosting | No | Free | Downloads can be refused; nothing is charged | Not needed |

## Limits, caps and guardrails

Nothing on this page can charge for use, so there are no caps or alerts to set. Anything new that can charge needs a hard stop and an alert before it's used.

## Free tiers and estimated use

What each service gives us free, and how far that goes. Checked Dec 23, 2026. "Used now" is what the provider's own page shows for December; the last two columns are **estimates** worked out from the code, so check them against real use once there are players.

| Service | Free tier | Used now | Estimated use per user | Users the free tier covers |
|---|---|---|---|---|
| GitHub raw file hosting | Free, no published allowance; heavy traffic can be slowed or refused | Not shown to us | A few small downloads a session from every game, kept on the device | Not published |

## Build and development tools

| Tool (maker) | Licence or terms | Used for | Where |
|---|---|---|---|
| **GitHub Actions** with `actions/checkout` | GitHub's terms; MIT | Writing the manifests and the Release | `.github/workflows` |
