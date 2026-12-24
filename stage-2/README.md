# Stage 2 access and follower data

- `ordo_access_matrix.json`: authoritative Ordo/path option access.
- `follower_framework.json`: follower record contract and resource invariants.
- `ordo_access_tests.json`: expected access outcomes for all six Ordo/path combinations.
- `follower_catalogue.template.json`: source-faithful record template; intentionally contains no invented follower entries.

## Access behavior
The builder must filter available Auxiliaries, unique Followers and unique equipment using the selected Ordo/path. Excluded options must be hidden from selection and rejected during roster validation. Re-evaluate access when either choice changes.

## Resource accounting
- Follower Capacity: one Retinue-wide pool, charged by each persistent follower's source-defined cost.
- Wargear Capacity: individual to each operative.
- Equipment Points: one Retinue-wide pool, charged by equipment entries.
- Pariah: apply the additional +1 Follower Capacity cost to each non-MACHINE Follower as a recruitment modifier.
- Auxiliaries: scenario assets, not persistent roster members; no XP and no wargear changes.

## Data quality
Follower records remain unpopulated until exact profiles, capacity costs, wargear and abilities have been transcribed from the source rules. The template's nulls are deliberate, not zero values.
