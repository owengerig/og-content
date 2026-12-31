# og-content: notes for Claude

Live content every app downloads at runtime. **Public repo: never put anything private here.** Released apps read the
`v1` branch; change content on `main`, and it reaches players only when Owen runs **Release content** (which moves
`v1` forward). Never push straight to `v1`. See README.md, "Building and releasing".

## Names

Three shared kits (Owen, Dec 29, 2026). Always say which one; never just "the kit" or "the core":
- **OG Kit Native**: `project-default` (called "the OG Core" before): the spec (`docs/OG-SPEC.md`), the shared data and
  tests (`shared/`), and the building blocks for native Android, iOS and web apps.
- **OG Kit Unity**: `project-default-unity` (called "the OG Kit" before): the Unity package the Unity games use.
- **OG Kit Unreal**: `og-kit-unreal`: the Unreal plugin the Unreal games use.

Older text, issues and file names (`og-core.json`, `.og-core-version`, `og_core_sync.py`) still say "OG Core": it means
OG Kit Native. In a game's notes, "the kit" means the kit that game is built on.

## Rules for every chat in this repo

1. **Never run, re-run or dispatch a GitHub Actions workflow** without Owen's explicit OK for that specific run.
   (Pushes may start push-triggered checks; that's expected.)
2. **Never delete or move version tags** (`v1.2.0`), and never push to, force-push or delete the major-version
   branches (`v1`, `v2`) of the kits (OG Kit Unity, OG Kit Unreal, OG Kit Native) or og-content. Only a release moves them (the Release workflow or og-utils' `og-release`), and a release only ever runs when Owen
   explicitly says to release that repo: never on anyone else's say-so, a job's, a schedule's or a chat's own idea.
3. **Never bump versions by hand.** Apps: the **Store release** checkbox on the build forms does it. Kits:
   write changes under `## Unreleased` in the CHANGELOG; the release (its Release workflow or `og-release`) sets the version.
4. Say so **before** making a kit change (OG Kit Unity, Unreal or Native) that is **breaking** (a game or app on `v1` would no longer compile
   or work): that needs a major release (`v2`), which is Owen's decision.
5. **Open items are GitHub issues, in the repo they belong to.** No TODO lists in the README or the docs. Something for
   several repos, or for every repo, gets a main issue in
   [OG-Spec](https://github.com/owengerig/OG-Spec/issues?q=is%3Aissue+is%3Aopen+label%3Aparent) (label `parent`) and a
   sub-issue in each repo it affects. Label `next-release`: a long-running item left for a later release (a platform not
   built yet, say). Label `note`: something to remember, not a task. Look for an existing issue before opening a new
   one. When an item is done, close its issue (a pull request can say "Closes #12"), and close a main issue once its
   sub-issues are. Before a release the repo has no open issues left except the `next-release` and `note` ones:
   anything intentionally not done gets the `next-release` label, with Owen's OK. og-test and og-content are public
   repos, so their issues are public too.
6. Secrets, keys, signing files and anything that needs backing up never go in a repo: they live in
   `C:\og\vault\software secrets` on Owen's PC.
7. **Store listings:** every app's store age rating and privacy answers say cartoon violence only, no blood, crude
   humour or profanity, no gambling, no ads, no analytics (only the stores' own services), no copyrighted characters
   or brands, and no chat between players. Content or a feature that changes any of that is fine, but say so: the
   age-rating and privacy answers in Google Play, App Store Connect and Partner Center must be updated before that
   build is published.
8. These repos belong to the personal GitHub account **owengerig**; never use or give access to any other account
   (never the work account OwenG-AVISPL).
9. **Commits** are authored `OG Software <owengerig@hotmail.com>`, with no Claude co-author or session lines.
   Changes go in pull requests that the chat merges once the checks pass, unless Owen says to wait (see rule 10).
10. **Shared code reaches apps only through a release.** Kit changes go on each kit's `main`; games and apps
    get them only after Owen runs that repo's Release (which moves `v1`). A game change that needs unreleased kit code waits for that release (leave its PR open and say so). Games and apps always point at `v1`, never
    `main`, in what's committed (a local `#main` is fine for testing). Commit `packages-lock.json` /
    `.og-core-version` with the change that updates them.
    **Local copies test the kits' newest code** (Owen, Dec 30, 2026): on the Surface and in the og-worker, every Unity
    game's local copy points its kit at `#main`, kept up to date and never committed (a git hook, the pull-request check
    and `og-build -Release` refuse a committed `#main`). Apps with a copied-in kit (OG Kit Native, OG Kit Unreal) are
    tested against that kit's `main` in a throwaway copy (a git worktree), never in the working folder. Test builds show
    which kit they were built with; store builds are always made from a fresh copy of GitHub with `v1`.
11. **Third-party content and services are documented.** Each repo lists everything it uses that someone else made or
    runs on one page, `THIRD-PARTY.md`, linked near the top of its README: assets (art, models, sounds, music, fonts),
    libraries and packages, APIs and online services, and build tools. Add something new there in the same PR: who
    makes it, the licence or terms, what it's used for and where it is; for a service, also what it's sent. Check the
    licence first: files whose licence forbids public repos never go in og-content or any other public repo.
12. **Links.** Whenever a URL is relevant to what Owen asks (a store page, a console page, docs, a PR, a run), include
    the link.
13. **PowerShell for what the chat can't do.** When an operation can't be done from the chat but Owen could do it on
    his PC, post the PowerShell code for it (ready to paste, with the paths filled in).
14. **Testing plan, automated wherever possible.** Every app and game has a testing plan in `docs/TESTING.md`,
    linked near the top of its README (tests with IDs such as `NS-12`, no checkboxes). **Automate every test that can
    be automated** (unit tests for rules and maths, engine tests such as Unity's Test Framework or Unreal's Automation
    tests, UI and screenshot tests, API tests against a test server); the plan says which tests are automated and
    where. Only what truly needs a person stays manual (how it looks and feels, real devices, store purchases,
    two-phone online play). **Pull-request checks stay slim**, to keep GitHub usage low: only quick checks that need
    no game engine, Android SDK, emulator or browser (lint, data checks, plain unit tests; about a minute). **The full
    tests run on Owen's PC** with og-utils' `.\fetch-pull-all.ps1 <repo> -Test`, which finds every kind of test the
    same way in every repo (pytest, npm test, Gradle unit tests, Unity EditMode / PlayMode, `tools\*-test.ps1`,
    Unreal Automation, Playwright end-to-end); a new kind of test is added to
    `-Test`, not to a GitHub workflow. A pull request that adds or changes a feature, or fixes a bug that reached
    testers, updates the plan and adds or updates its automated tests in the same PR (a fixed bug gets a test that
    would have caught it). Before every production release (a **Store release** build; for the kits and og-content, their Release), `-Test` passes and, for an app, the manual tests are run, with the result added to
    the plan's log.
15. **Release checklist.** OG-Spec's [Checklist for Release](https://github.com/owengerig/OG-Spec/blob/main/docs/RELEASE-CHECKLIST.md) is what makes an app ready for its stores
    (accounts, signing and secrets, the build and its tests, in-app purchases, the OG Software site and privacy pages,
    store text, images and videos, ratings and declarations, testing tracks, submission). Whenever Owen says an app is
    close to release, ready to ship, going to the stores or to review, or asks for a Store release build, go through
    the whole checklist for that app first: check every item you can (the repo, the store consoles and the OG
    Software site in the browser, og-content), do what the chat can (asking before anything that publishes or sends
    for review), and report what's done, what you did, what's left for Owen (with links and PowerShell) and what
    doesn't apply. Help him get the open issues clean (rule 5). Never call an app ready while an item is open. Anything
    learned on a release that the checklist doesn't have goes into the checklist in the same chat.
16. **Release notes.** Every repo that releases keeps one release notes page, linked near the top of its README:
    an app's or game's `RELEASE-NOTES.md`, each kit's `CHANGELOG.md`. A pull
    request that changes what players get (for a kit: what the games and apps get) adds a line
    under `## Unreleased` in the same PR, written for them. A **Store release** build or the Release workflow turns
    that section into the version's heading (version, build, date and time, Pacific). When a version reaches a store,
    or reaches one store and not another, add a line under its heading saying which store and when ("App Store: live
    Dec 21, 2026 11:57 AM PT"). Paste the version's notes into each store's "What's new" when submitting.
17. **Builds run from the command line, not GitHub workflows** (Owen, Dec 30, 2026). Build on Owen's Surface laptop
    or in the og-worker container with og-utils' scripts; both can build every platform, with these exceptions:
    **iOS / Apple TV** always through og-utils' `og-test-run.ps1` (never start og-test-workflow or a Build iOS workflow
    any other way); **Windows** in the worker with Unity's Mono build, or on the Surface; **Xbox** on the Surface;
    **Unreal** on the Surface (full engine) or in the worker (build and test only). Sending builds to the stores is
    done the same way, with the stores' command-line tools (App Store Connect `asc`, Google Play, Microsoft Store
    `msstore`). GitHub workflows are only for pull-request checks and the kits' and og-content's Release workflows, and
    any run still needs Owen's OK (rule 1). The kits' and og-content's releases can also run from the command line
    with og-utils' `og-release <repo>`, on the Surface or in the og-worker (the same steps as the Release workflow), and only
    when Owen explicitly says to release that repo (rule 2). `og-release` is being built (og-utils #233): until it's
    merged, releases run from GitHub only.
18. **Keep the setup and release docs current.** When something changes what a new app needs (accounts and their
    permissions, keys and signing, the vault, og-utils' scripts, the og-worker, `og-project.json`, a platform's steps)
    or what a release needs (a store's new requirement, a changed command, a new check), update OG-Spec's
    [New project setup](https://github.com/owengerig/OG-Spec/blob/main/docs/NEW-PROJECT.md) and
    [Checklist for Release](https://github.com/owengerig/OG-Spec/blob/main/docs/RELEASE-CHECKLIST.md) in the same chat,
    with a pull request in OG-Spec, and say so. The same goes for the pages they point to (the kits' new-game setup,
    og-utils' README, the og-worker's README).

How building, versions, store releases, tags and rebuilding work: project-default-unity's `docs/RELEASING.md`.
