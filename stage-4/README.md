# Stage 4 — Retinue roster model and validation contract

## Purpose

Stage 4 defines the canonical data model and validation order for an Acolyte V3 Retinue. It is designed to support the eventual New Recruit catalogue while keeping the game rules independent of the catalogue format.

## Files

- `retinue_roster_schema.json`: roster structure, resource scopes, known Acolyte starting profile, and the known leader advancement table.
- `retinue_validation_spec.json`: validation sequence, hard errors, calculated values, and source-dependent items that remain deferred.

## Three separate resource ledgers

1. **Follower Capacity** — one Retinue-wide pool used by persistent Followers. The starting value is 3. The Acolyte gains +1 at levels 4, 8, 12, 16, and 20. Pariah adds +1 to the effective cost of each non-MACHINE persistent Follower.
2. **Wargear Capacity** — an individual allowance for each operative. The Acolyte starts at 4 and gains +1 at levels 4, 8, 12, 16, and 20. Follower values must come from the source rules.
3. **Equipment Points (EP)** — one shared Retinue-wide pool. The total allowance is not present in the available notes, so it remains null and cannot yet be used for final validation.

These pools must never be merged or substituted for one another.

## Validation philosophy

- Draft rosters may be assembled with incomplete placeholder records.
- A roster cannot be marked rules-validated or release-ready while required source fields are unknown.
- Ordo/path access is fail-closed: no explicit allow record means the option is unavailable.
- Auxiliaries are scenario assets, not persistent Followers. They do not gain XP and their default wargear cannot be changed.
- No keyword, profile, cost, ability, or equipment effect is inferred from a name or theme.

## Progression caveats

The known leader advancement thresholds are recorded through level 20. The notes do not establish the repeatable threshold/benefit above level 20, XP-spending procedure, or follower progression. Those remain explicitly deferred rather than guessed.

## New Recruit implementation

The JSON files are the rules/source model. They are not themselves New Recruit catalogue files. The `.gst` and `.cat` remain the separate Builder integration layer. The [official New Recruit homebrew tutorial](https://www.newrecruit.eu/tutorials/homebrew) describes importing a GitHub repository into the Data Editor, publishing changes, and testing the updated repository in the Builder.

## Next stage

When the Player Rules and Equipment PDFs are available again, populate the follower, auxiliary, equipment, Battle Honour, and EP allowance data. Then generate catalogue entries and enforce the validated restrictions in the Builder.
