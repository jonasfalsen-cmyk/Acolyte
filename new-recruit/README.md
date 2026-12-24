# Standalone New Recruit prototype

This folder contains the first independent Acolyte V3 BattleScribe/New Recruit catalogue scaffold.

## Files
- `Acolyte.gst`: standalone system definition and Acolyte/operative/weapon profile types.
- `Acolyte Retinue.cat`: one-force Retinue catalogue with the Level 0 Acolyte profile.

## Design boundary
No Kill Team 2021 catalogue, faction file, profile, weapon entry, or game rule is imported. The catalogue format is used only as New Recruit's data interchange format.

## Prototype status
The catalogue now exposes one-choice groups for Ordo, Puritan/Radical path, and all six backgrounds. These are real catalogue selections with one-selection minimum/maximum constraints; the rule text remains descriptive.

This is still an early prototype, not a validated playable roster builder. In particular, Ordo/path-dependent availability, XP-driven stat changes, follower capacity accounting, individual Wargear Capacity, shared Retinue EP, equipment options, and auxiliary restrictions are not yet enforced by the catalogue. The next pass should implement followers and the two separate resource systems before attempting campaign automation.

The repository has not yet been imported and tested in New Recruit Builder. The catalogue XML is structurally authored against the BattleScribe/New Recruit catalogue format, but no successful in-app validation is claimed.

The source of truth for game rules remains `../stage-1/`.
