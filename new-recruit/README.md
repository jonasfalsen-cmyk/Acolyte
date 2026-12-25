# Standalone New Recruit prototype

This folder contains the first independent Acolyte V3 BattleScribe/New Recruit catalogue scaffold.

## Files
- `Acolyte.gst`: standalone system definition and Acolyte/operative/weapon profile types.
- `Acolyte Retinue.cat`: one-force Retinue catalogue with the Level 0 Acolyte profile.
- `field_mapping.json`: canonical roster-data to New Recruit profile/selection mapping, including the boundary between catalogue display and external validation.

## Add the system to New Recruit

The supported homebrew workflow is through the **New Recruit Data Editor**, not by importing the two XML files as an ordinary roster:

1. Keep this repository's GitHub access private unless you have deliberately separated all private/source material into a different repository. The repository currently contains source PDFs.
2. Install the New Recruit Data Editor and Builder from the official [Downloads page](https://www.newrecruit.eu/downloads).
3. In the Data Editor, configure a GitHub fine-grained token with access to this private repository. New Recruit's [homebrew tutorial](https://www.newrecruit.eu/tutorials/homebrew) specifies Contents read/write and Administration read/write permissions for its fork/import workflow. Treat the token like a password.
4. In the Editor choose **Systems → Add system → Import from GitHub**, then enter `jonasfalsen-cmyk/Acolyte`. Use the repository and import it into your account.
5. In the Builder choose **Add more games → Add from Github**, enter the imported repository name, select **Latest changes**, and add the system.
6. Create a list and exercise the Acolyte Leader's Ordo, path, background, Follower and equipment selections.

If New Recruit cannot access this private repository or import its layout, stop there rather than making the repository public: it contains the source PDFs. The safe fallback is to create a separate New Recruit data-only repository containing just `Acolyte.gst`, `Acolyte Retinue.cat`, and the required catalogue metadata. The XML files are structurally tested here, but an actual New Recruit Editor/Builder import has not yet been performed or confirmed.

## Design boundary
No Kill Team 2021 catalogue, faction file, profile, weapon entry, or game rule is imported. The catalogue format is used only as New Recruit's data interchange format.

## Ordo access and follower data (Stage 2)
The six Ordo/path combinations have expected outcomes in `../stage-2/ordo_access_tests.json`. A blank follower record template is provided in `../stage-2/follower_catalogue.template.json`; null values are intentional until transcribed from the source rules.
`../stage-2/ordo_access_matrix.json` is the authoritative access matrix: Ordo determines allied Auxiliary and unique equipment availability, while Puritan/Radical modifies that access and can exclude or replace options. The builder must hide unavailable choices and validate saved rosters against the selected Ordo/path. `../stage-2/follower_framework.json` defines the follower data contract and keeps Retinue Follower Capacity, per-operative Wargear Capacity, and shared Retinue EP separate.

## Follower access rule

The catalogue now includes a visible `Common Followers` rule on the Acolyte Leader: every Follower not explicitly designated Ordo-specific by the source rules is available to Malleus, Xenos, and Hereticus, for both Puritan and Radical paths. Common access does not bypass capacity, keywords, creation choices, or equipment restrictions. This is explanatory roster text; it is not yet a dynamic filter or a substitute for the JSON access validator.

## Prototype status
The catalogue exposes one-choice groups for Ordo, Puritan/Radical path, and all six backgrounds. These are real catalogue selections with one-selection minimum/maximum constraints. The separate Stage 2 access matrix now records which allied Auxiliaries, unique Followers, and unique equipment are available for each Ordo/path combination. Conditional hiding and validation in the New Recruit catalogue are not yet wired up.

This is still an early prototype, not a validated playable roster builder. In particular, Ordo/path-dependent availability, XP-driven stat changes, follower capacity accounting, individual Wargear Capacity, shared Retinue EP, equipment options, and auxiliary restrictions are not yet enforced by the catalogue. The next pass should implement followers and the two separate resource systems before attempting campaign automation.

The repository has not yet been imported and tested in New Recruit Builder. A local structural test suite is provided: `python -m unittest discover -s tests -v`. It checks XML well-formedness, unique IDs, game-system/profile references, single-choice leader groups, and the common-Follower rule. These checks do not replace a successful in-app import; no New Recruit Builder validation is claimed.

The source of truth for game rules remains `../stage-1/`.

## Draft Follower character-creator pool

The catalogue now exposes eight draft Follower entries imported from `../reference/killteam_ru_acolyte_import.json` to exercise the New Recruit selection/profile layout. Every entry is visibly marked provisional. The reference site's combined Hit characteristic is stored separately as `Reference Hit (provisional)` and is **not** mapped to BS or WS. Its Equipment Capacity is stored separately as `Reference Equipment Capacity (provisional)` and is **not** treated as the user's Wargear Capacity or Follower Capacity. Blank BS, WS, Follower Capacity Cost, Wargear Capacity, and Keywords are intentional. Every draft operative profile now also has Level 0 and XP 0 fields so the player can record persistent advancement in New Recruit; actual Follower progression effects remain pending source transcription. Access remains unresolved except for Gyrinx, whose Xenos Radical restriction comes from the user's existing matrix. These draft entries are not rules-validated or release-ready.

## Draft equipment creator pools

The catalogue exposes 38 provisional Wargear entries, 31 provisional Basic Equipment entries, and 11 provisional Rare Equipment entries from the temporary reference index. Wargear is separated into Armor, Pistols, Ranged Weapons, and Melee Weapons; each operative has its own links to those categories plus Equipment and Rare Items. The visible item names carry a trailing asterisk after their reference cost (for example, Boltgun (3*)) so the temporary values cannot be mistaken for confirmed Acolyte V3 costs. Reference WP and reference EP use dedicated New Recruit cost types, deliberately separate from authoritative EP and per-operative Wargear Capacity. Do not use the reference values to validate a roster.

The Retinue force now carries a required Ordo choice at the top. Puritan/Radical is nested under each Ordo. The Acolyte Leader remains a single root unit entry and has a Background choice; its obsolete separate Path choice has been removed. The eight provisional Followers remain separate root links. Each operative has its own six equipment-category links.

Weapon-upgrade candidates are still in the Equipment category. Their exact compatibility with individual weapons has not yet been transcribed from the Acolyte V3 Equipment Rules, so no upgrade is automatically attached to a weapon yet. Do not assume every listed upgrade is compatible with every weapon. Follower-specific equipment restrictions, item effects, quantity limits, and final costs also remain pending source transcription.

New Recruit's changelog documents collapsible categories and a Display Group field for subheadings, but this catalogue's actual category behaviour and automatic Ordo minimum-fill still require an in-app Builder test after updating the game. The structural tests validate XML structure and links only; they do not prove the rendered UI or conditional eligibility.


## Campaign companion

The browser-based campaign companion is documented in `../creator/README.md`. It supports persistent Follower instances, individual Wargear Capacity ledgers, shared EP, game history, XP thresholds, leader level milestones, browser autosave and portable JSON campaign saves. It complements the New Recruit catalogue; it does not pretend the campaign JSON is a native New Recruit roster file.


## Builder ordering update

The Ordo selection is exposed as the first catalogue-root choice (rather than a Force Entry child), with a required single selection. Puritan/Radical remains nested beneath the chosen Ordo. Leader and Follower equipment links now carry explicit `sortIndex` values and collapsible presentation flags, with the intended category order preserved and Rare Items last. This is a catalogue-structure change; verify the rendered order and collapse behaviour in New Recruit Builder after updating the game data.


## Restricted equipment eligibility test

**Optimised Gait (1*)** has been removed from the general Equipment pool and is now linked only from the Canid, Servitor, and Tech-Adept Background entries. For the Leader, the equipment option is nested under the Tech-Adept choice, so another Background does not expose it. The single-item links are intentionally not collapsible. The displayed reference cost remains provisional; this change tests eligibility presentation only and does not confirm the item's final cost or effect.


## Retinue creation configuration

Ordo is represented as a standalone `upgrade` selection entry assigned to the New Recruit Configuration category. Its nested Ordo group is required exactly once; Puritan/Radical remains nested beneath the selected Ordo. This follows the army-level configuration selection pattern used by Warhammer 40,000 catalogues, rather than exposing the Ordo group itself as a root unit link.
