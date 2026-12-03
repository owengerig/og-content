# og-content: notes for Claude

Live content every app downloads at runtime. **Public repo: never put anything private here.** Released apps read the
`v1` branch; change content on `main`, and it reaches players only when Owen runs **Release content** (which moves
`v1` forward). Never push straight to `v1`. See README.md, "Building and releasing".

## Rules for every chat in this repo

1. **Never run, re-run or dispatch a GitHub Actions workflow** without Owen's explicit OK for that specific run.
   (Pushes may start push-triggered checks; that's expected.)
2. **Never delete or move version tags** (`v1.2.0`), and never push to, force-push or delete the major-version
   branches (`v1`, `v2`) of the kit, the OG Core or og-content. Only their Release workflows move them.
3. **Never bump versions by hand.** Apps: the **Store release** checkbox on the build forms does it. Kit / OG Core:
   write changes under `## Unreleased` in the CHANGELOG; the Release workflow sets the version.
4. Say so **before** making a kit or OG Core change that is **breaking** (a game or app on `v1` would no longer compile
   or work): that needs a major release (`v2`), which is Owen's decision.
5. The README's **TODO** section is a numbered list with no checkboxes (one numbering per repo), so Owen can say
   "TODO N is done"; when an item is removed, renumber the ones after it.
6. Secrets, keys and signing files never go in a repo: they live in `C:\og\vault\software secrets` on Owen's PC.
7. Content rules: no blood, no crude humour or profanity, no copyrighted characters or brands.
8. These repos belong to the personal GitHub account **owengerig**; never use or give access to any other account.

How building, versions, store releases, tags and rebuilding work: project-default-unity's `docs/RELEASING.md`.
