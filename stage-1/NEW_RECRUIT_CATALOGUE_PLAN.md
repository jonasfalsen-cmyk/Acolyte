# New Recruit catalogue implementation plan

## Verified workflow

The official New Recruit homebrew tutorial says to begin from an existing GitHub game-data repository, import/fork it in the New Recruit Data Editor, edit catalogues there, commit and push, then add the repository in the Builder using Add from Github.

Official tutorial: https://www.newrecruit.eu/tutorials/homebrew

A New Recruit system normally contains:
- A System Catalogue (.gst): shared game rules, profile types and force structure.
- One or more Faction Catalogues (.cat): selectable operatives, profiles, options and faction-specific rules.

Reference catalogue-development guide: https://github-wiki-see.page/m/DerTanteKethe/custom40k-homebrew-system/wiki/NewRecruit-Data-Author-Tutorial

## Proposed Acolyte structure

- System: Acolyte V3, based on the Kill Team 2021 game system.
- Faction catalogue: Acolyte Retinue.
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

1. Import the official Kill Team 2021 system repository in the New Recruit Data Editor.
2. Save an Acolyte-specific fork/repository and retain the upstream system catalogue and compatible Kill Team profile definitions.
3. Create the Acolyte Retinue faction catalogue and its root force.
4. Add the leader entry and profile, then implement mutually exclusive Ordo, path and background options.
5. Implement characteristic and capacity progression with catalogue modifiers/constraints where supported.
6. Add follower and equipment catalogues in later stages.
7. Push the data and test list creation in the New Recruit Builder, including invalid combinations and boundary cases.

## Current limitation

The GitHub integration available to this task can read and write the user's Acolyte repository, but its attempts to retrieve the public BSData/wh40k-killteam catalogue files returned 404. The New Recruit Editor is therefore the safest next step for importing the upstream system and preserving valid catalogue IDs and relationships. No speculative .gst/.cat files are being published as if they were tested.

## References

- New Recruit homebrew tutorial: https://www.newrecruit.eu/tutorials/homebrew
- Kill Team 2021 data repository: https://github.com/BSData/wh40k-killteam
- Catalogue author tutorial: https://github-wiki-see.page/m/DerTanteKethe/custom40k-homebrew-system/wiki/NewRecruit-Data-Author-Tutorial
