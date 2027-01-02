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

The same rules are in every OG Software repo and on OG-Spec's [Rules for Claude](https://github.com/owengerig/OG-Spec/blob/main/docs/CLAUDE-RULES.md) page (rule 21).

1. **Never run, re-run or dispatch a GitHub Actions workflow** without Owen's explicit OK for that specific run.
   (Pushes may start push-triggered checks; that's expected.)
2. **Never delete or move version tags** (`v1.2.0`), and never push to, force-push or delete the major-version
   branches (`v1`, `v2`) of the kits (OG Kit Unity, OG Kit Unreal, OG Kit Native) or og-content. Only a release moves
   them (og-utils' `og-release`, or the GitHub Release workflow when Owen asks for that run), and a release only ever
   runs when Owen explicitly says to release that repo: never on anyone else's say-so, a job's, a schedule's or a
   chat's own idea.
3. **Never bump versions by hand.** Apps: a store release (`og-build <repo> -Release`) does it. Kits and og-content:
   write changes under `## Unreleased` in the CHANGELOG; the release (`og-release`) sets the version.
4. Say so **before** making a kit change (OG Kit Unity, Unreal or Native) that is **breaking** (a game or app on `v1`
   would no longer compile or work): that needs a major release (`v2`), which is Owen's decision.
5. **Open items are GitHub issues, in the repo they belong to.** No TODO lists in the README or the docs. Something for
   several repos, or for every repo, gets a main issue in
   [OG-Spec](https://github.com/owengerig/OG-Spec/issues?q=is%3Aissue+is%3Aopen+label%3Aparent) (label `parent`) and a
   sub-issue in each repo it affects. Label `next-release`: a long-running item left for a later release (a platform not
   built yet, say). Label `note`: something to remember, not a task. Look for an existing issue before opening a new
   one. When an item is done, close its issue (a pull request can say "Closes #12"), and close a main issue once its
   sub-issues are. Before a release the repo has no open issues left except the `next-release` and `note` ones:
   anything intentionally not done gets the `next-release` label, with Owen's OK. og-test and og-content are public
   repos, so their issues are public too.
6. **Secrets**, keys, signing files and anything that needs backing up never go in a repo: they live in
   `C:\og\vault\software secrets` on Owen's PC (the og-worker reads the NAS's copy, which only Owen's
   `update-vault.ps1` writes). Never show a secret in a chat, a log, a job's text or its output: look at
   `credentials.txt` only through og-utils' `og-mask`, and send output that might hold one through `og-mask -`. If a
   secret shows up somewhere anyway, tell Owen where, so he can decide whether to replace it.
7. **Store listings:** every app's store age rating and privacy answers say cartoon violence only, no blood, crude
   humour or profanity, no gambling, no ads, no analytics (only the stores' own services), no copyrighted characters
   or brands, and no chat between players. Content or a feature that changes any of that is fine, but say so: the
   age-rating and privacy answers in Google Play, App Store Connect and Partner Center must be updated before that
   build is published. (OG Games is the exception Owen chose: simulated gambling, Teen / PEGI 18.)
8. These repos belong to the personal GitHub account **owengerig**; never use or give access to any other account
   (never the work account OwenG-AVISPL). A machine whose own git or `gh` is signed in to another account (the
   builder laptop) never uses that sign-in: work there through the og-worker or the read-only token its scripts use.
9. **Commits** are authored `OG Software <owengerig@hotmail.com>`, with no Claude co-author or session lines.
   Changes go in pull requests that the chat merges once the checks pass, unless Owen says to wait (see rule 10).
   While GitHub can't run the checks (the billing block, Owen, Dec 30, 2026), run the repo's quick checks in the chat
   or the og-worker where you can, and merge.
10. **Shared code reaches apps only through a release.** Kit changes go on each kit's `main`; games and apps
    get them only after Owen releases that kit (`og-release`, which moves `v1`). A game change that needs unreleased
    kit code waits for that release (leave its PR open and say so). Games and apps always point at `v1`, never
    `main`, in what's committed. Commit `packages-lock.json` / `.og-core-version` with the change that updates them.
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
    After changing a `THIRD-PARTY.md`, rebuild OG-Spec's [third-party map](https://github.com/owengerig/OG-Spec/blob/main/docs/third-party-map.html)
    (og-utils' `og-third-party-map`, or `python tools\third_party_map.py`) and commit it to OG-Spec in the same chat.
12. **Links.** Whenever a URL is relevant to what Owen asks (a store page, a console page, docs, a PR, a run), include
    the link.
13. **PowerShell for what the chat can't do.** When an operation can't be done from the chat or the og-worker but Owen
    could do it on his PC, post the PowerShell code for it (ready to paste, with the paths filled in).
14. **Testing plan, automated wherever possible.** Every app and game has a testing plan in `docs/TESTING.md`,
    linked near the top of its README (tests with IDs such as `NS-12`, no checkboxes). **Automate every test that can
    be automated** (unit tests for rules and maths, engine tests such as Unity's Test Framework or Unreal's Automation
    tests, UI and screenshot tests, API tests against a test server); the plan says which tests are automated and
    where. Only what truly needs a person stays manual (how it looks and feels, real devices, store purchases,
    two-phone online play). **Pull-request checks stay slim**, to keep GitHub usage low: only quick checks that need
    no game engine, Android SDK, emulator or browser (lint, data checks, plain unit tests; about a minute). **The full
    tests run in the og-worker or on the Surface** with og-utils' `fetch-pull-all <repo> -Test`, which finds every kind
    of test the same way in every repo (pytest, npm test, Gradle unit tests, Unity EditMode / PlayMode,
    `tools\*-test.ps1`, Unreal Automation, Playwright end-to-end); a new kind of test is added to `-Test`, not to a
    GitHub workflow. A pull request that adds or changes a feature, or fixes a bug that reached testers, updates the
    plan and adds or updates its automated tests in the same PR (a fixed bug gets a test that would have caught it).
    Before every production release (a store release build; for the kits and og-content, their release), `-Test`
    passes and, for an app, the manual tests are run, with the result added to the plan's log.
15. **Release checklist.** OG-Spec's [Checklist for Release](https://github.com/owengerig/OG-Spec/blob/main/docs/RELEASE-CHECKLIST.md) is what makes an app ready for its stores
    (accounts, signing and secrets, the build and its tests, in-app purchases, the OG Software site and privacy pages,
    store text, images and videos, ratings and declarations, testing tracks, submission). Whenever Owen says an app is
    close to release, ready to ship, going to the stores or to review, or asks for a store release build, go through
    the whole checklist for that app first: check every item you can (the repo, og-content, the stores through
    og-utils' store tools, and only for what they can't do, the consoles and the OG Software site in the browser: rule
    19), do what the chat can (asking before anything that publishes or sends for review), and report what's done,
    what you did, what's left for Owen (with links and PowerShell) and what doesn't apply. Help him get the open issues
    clean (rule 5). Never call an app ready while an item is open. Anything learned on a release that the checklist
    doesn't have goes into the checklist in the same chat.
16. **Release notes.** Every repo that releases keeps one release notes page, linked near the top of its README:
    an app's or game's `RELEASE-NOTES.md`, each kit's `CHANGELOG.md`. A pull
    request that changes what players get (for a kit: what the games and apps get) adds a line
    under `## Unreleased` in the same PR, written for them. A store release build or `og-release` turns
    that section into the version's heading (version, build, date and time, Pacific). When a version reaches a store,
    or reaches one store and not another, add a line under its heading saying which store and when ("App Store: live
    Dec 21, 2026 11:57 AM PT"). Each store's "What's new" comes from the version's notes when submitting.
17. **Builds and releases run from the command line, not GitHub workflows** (Owen, Dec 30, 2026). Build in the
    og-worker or on Owen's Surface laptop with og-utils' scripts; both can build every platform, with these exceptions:
    **iOS / Apple TV** always through og-utils' `og-test-run` (never start og-test-workflow or a Build iOS workflow
    any other way); **Windows** in the worker with Unity's Mono build, or on the Surface; **Xbox** on the Surface;
    **Unreal** on the Surface (full engine; also Unreal for Android) or in the worker (build and test only). Builds go
    to the stores with `og-build -Upload` and og-utils' store tools (`og-asc`, `og-play`, `og-msstore`). The kits' and
    og-content's releases run with `og-release <repo>`, on the Surface or in the og-worker, only when Owen explicitly
    says to release that repo (rule 2). GitHub workflows are only for pull-request checks; the Release workflows are
    kept as a fallback, run only when Owen asks for that run (rule 1).
18. **Keep the setup and release docs current.** When something changes what a new app needs (accounts and their
    permissions, keys and signing, the vault, og-utils' scripts, the og-worker, `og-project.json`, a platform's steps)
    or what a release needs (a store's new requirement, a changed command, a new check), update OG-Spec's
    [New project setup](https://github.com/owengerig/OG-Spec/blob/main/docs/NEW-PROJECT.md),
    [Checklist for Release](https://github.com/owengerig/OG-Spec/blob/main/docs/RELEASE-CHECKLIST.md) and
    [Which tool for what](https://github.com/owengerig/OG-Spec/blob/main/docs/TOOLS.md) in the same chat,
    with a pull request in OG-Spec, and say so. The same goes for the pages they point to (the kits' new-game setup,
    og-utils' README, the og-worker's README).
19. **The command line and the og-worker first, the browser last.** For any job, use the command that does it (OG-Spec's
    [Which tool for what](https://github.com/owengerig/OG-Spec/blob/main/docs/TOOLS.md): `gh`, og-utils' `og-build`,
    `og-release`, `og-test-run`, `fetch-pull-all`, the store tools `og-asc`, `og-play`, `og-msstore`), run in the
    og-worker where it can, else on the Surface. A browser (a store console, a website) is only for a step no command
    can do; say which step and why. When a step needs the browser only because a command is missing, open an og-utils
    issue for that command (or add it), so the next time it isn't needed.
20. **og-worker jobs** (`S:\software\my-software\jobs`) run without anyone approving them, so a job's text only asks
    for what the chat could do without asking Owen: never a release (unless the job's text says "Owen asks: release
    `<repo>`", which `og-release` checks), a workflow run, sending for review, publishing, a `--write` store command or
    deleting what can't be restored, unless Owen asked for that in this chat. No secret in a job's text. Read the
    job's results in `jobs\done` before telling Owen it worked.
    Queue it with og-utils' `og-job add <file.md>` where the chat can run scripts, and **tell Owen about the failed jobs
    it lists every time a job is queued** ("queued, but 3 jobs failed earlier: ..."); a chat that can only write files
    reads `jobs\FAILED-JOBS.txt` after adding one (no such file: none failed).
    **Retry a failed job (`og-job retry`) only if Owen asked for retries**, in the job's text or in the chat: at most 3 times,
    unless he gave another number, each time after fixing why it failed. He didn't ask, or they're used up: leave it failed
    and tell him. Ask him before `og-job dismiss`.
21. **These rules are kept in one place.** OG-Spec's [Rules for Claude](https://github.com/owengerig/OG-Spec/blob/main/docs/CLAUDE-RULES.md)
    holds them, with the names section. When a rule changes (Owen's new decision, or a change he asks for), update
    that page and the rules section of every repo's `CLAUDE.md` in the same chat, with a pull request in each (StoryHub:
    into `dev`, then the `dev` → `main` release), and say so. Rule numbers never change: a new rule gets the next
    number, and a rule that no longer applies stays as "(retired)". A rule for one repo only goes in that repo's own
    section of its `CLAUDE.md`, not here.
22. **Third-party services: re-check their limits whenever we use them in a new way.** Any change that creates, reads,
    updates or deletes data through someone else's service (the stores' APIs, GitHub, Cloudflare, AWS, Unity Gaming
    Services, Epic, Google Cloud, Stripe, a data provider) gets a task issue to re-check that service's limits and caps
    (rate limits and quotas, free-tier and paid caps, costs, size limits, rules like Google Play's one open edit at a
    time, keys or tokens that expire) and whether our wrapper (`og-play`, `og-asc`, `og-msstore`, `gh`, the app's own
    client) handles them: retries and waiting, clear errors, staying under the caps. The issue goes in the repo of the
    wrapper (og-utils for its tools), else the repo that uses the service, labelled `third-party-limits`. Look for an
    open one for that service first and add a comment to it instead of opening another. What's found goes in that
    repo's `THIRD-PARTY.md` entry for the service (rule 11) and, for a tool, in OG-Spec's
    [Which tool for what](https://github.com/owengerig/OG-Spec/blob/main/docs/TOOLS.md).

How building, versions, store releases, tags and rebuilding work: project-default-unity's `docs/RELEASING.md`.
