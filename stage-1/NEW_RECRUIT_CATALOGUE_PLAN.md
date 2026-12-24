# New Recruit catalogue implementation plan

## Verified workflow

The official New Recruit homebrew tutorial says to begin from an existing GitHub game-data repository, import/fork it in the New Recruit Data Editor, edit catalogues there, commit and push, then add the repository in the Builder using Add from Github.

Official tutorial: https://www.newrecruit.eu/tutorials/homebrew

A New Recruit system normally contains:
- A System Catalogue (.gst): shared game rules, profile types and force structure.
- One or more Faction Catalogues (.cat): selectable operatives, profiles, options and faction-specific rules.

Reference catalogue-development guide: https://github-wiki-see.page/m/DerTanteKethe/custom40k-homebrew-system/wiki/NewRecruit-Data-Author-Tutorial

## Proposed Acolyte structure

- System: a standalone custom Acolyte V3 game system definition (`Acolyte.gst`). Do not base it on, import, or inherit Kill Team 2021 rules or catalogue data.
- Catalogue: Acolyte Retinue (`Acolyte Retinue.cat`).
- Root force/list: one persistent Acolyte leader, with Retinue members represented as selectable roster entries.
- Leader profile: M, APL, BS, WS, SV, W plus the leader's starting specialism, Wargear Capacity and Deployment Value.
- Leader creation options: exactly one Ordo, one Puritan/Radical path and one background.
- Ordo/path options: unlock the relevant auxiliary choices, unique followers and unique equipment.
- Progression: level/XP fields and unlocks for ploys, characteristic improvements, Battle Honours, Follower Capacity and Wargear Capacity.

## Rules that need explicit catalogue modelling

1. Follower Capacity is a Retinue-level selection budget. A normal follower consumes one selection; entries marked as two selections consume two. Pariah adds one extra capacity cost to each non-MACHINE follower.
2. Wargear Capacity (WP) is individual to each persistent operative.
3. Equipment Points (EP) are a separate Retinue-wide equipment allowance. Do not model EP as an operative's WP.
4. Auxiliaries are scenario-level support, not persistent roster members, and do not gain experience.
5. Ordo changes in a campaign invalidate former-Ordo benefits, equipment, followers and their accumulated experience. This campaign reset may require external roster tracking if the catalogue format cannot express it safely.

## Implementation and validation sequence

1. Import the standalone `Acolyte.gst` and `Acolyte Retinue.cat` into the New Recruit Data Editor as an independent custom system.
2. Validate the system/catalogue XML and stable ID references in the editor; do not attach upstream Kill Team rules or profile assumptions.
3. Keep the Acolyte Retinue root force at exactly one Acolyte leader.
4. Implement mutually exclusive Ordo, path and background options.
5. Add persistent Follower entries and separate Wargear/Equipment groups, preserving common access and explicit Ordo/path restrictions.
6. Implement characteristic and capacity progression with catalogue modifiers/constraints only where New Recruit supports them; keep complex roster-wide validation in the canonical validator if needed.
7. Push the data and test list creation in New Recruit Builder, including invalid combinations and boundary cases.

## Current limitation

The current repository contains a standalone custom `.gst` and `.cat` scaffold. XML structure and IDs can be checked in repository tests, but an actual New Recruit Data Editor import and Builder roster-creation test have not yet been performed. No Kill Team 2021 dependency is intended or permitted.

## References

- New Recruit homebrew tutorial: https://www.newrecruit.eu/tutorials/homebrew
- Kill Team 2021 data repository: https://github.com/BSData/wh40k-killteam
- Catalogue author tutorial: https://github-wiki-see.page/m/DerTanteKethe/custom40k-homebrew-system/wiki/NewRecruit-Data-Author-Tutorial
