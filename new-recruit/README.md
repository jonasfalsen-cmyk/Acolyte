# Standalone New Recruit prototype

This folder contains the first independent Acolyte V3 BattleScribe/New Recruit catalogue scaffold.

## Files
- `Acolyte.gst`: standalone system definition and Acolyte/operative/weapon profile types.
- `Acolyte Retinue.cat`: one-force Retinue catalogue with the Level 0 Acolyte profile.

## Design boundary
No Kill Team 2021 catalogue, faction file, profile, weapon entry, or game rule is imported. The catalogue format is used only as New Recruit's data interchange format.

## Prototype status
This is an initial structural scaffold, not yet a validated playable roster builder. The next implementation passes must add:
1. Ordo and Puritan/Radical selection logic.
2. All six backgrounds and their abilities.
3. XP progression and derived Follower Capacity / Wargear Capacity.
4. Follower selection and capacity costs.
5. Individual operative Wargear Capacity versus shared Retinue EP.
6. Equipment and weapon options, plus auxiliary restrictions.

The source of truth for game rules remains `../stage-1/`.
