# Florida Department of Revenue parcel points

Private build candidate for the 2026Ppar release. The 14 included counties
have 1,575,188 retained points. The other 53 counties have no rows here.
A parcel center can be far from a building. This table is a projection
for address matching, not a full assessment roll or a building inventory.

## Rebuild from verified inputs

Use Python 3.13 in a fresh checkout. Supply the reviewed Parquet projections
named florida-NNNNN.parquet. The manifest records the original ZIP and
projection hashes separately. The build never downloads from the state.

```sh
git clone --depth=1 https://github.com/queria-io/dataset-shared.git shared
uv sync
uv run python prepare.py /path/to/projections
python3 shared/scripts/check_models.py models
uv run dbt build --profiles-dir ci
```

Join by county_code and source_id within this snapshot. The ID refers to a
source record, not a stable property identifier. Source rows with missing
or unsupported street numbers, ZIPs or coordinates are filtered upstream.
Conflicting positions for one house number, street and ZIP are excluded
within the county. City is the reported situs city.

The source returned HTTP 429 during the earlier acquisition. Keep the
download paused. This repository contains neither the inputs nor an
automatic publication workflow. Review protected-address exclusions,
Florida public records law and source-specific terms before distribution.
Credit the Florida Department of Revenue and county property appraisers.

Checked with dbt on 2027-01-02 JST. All 14 projection hashes matched.
The model, county counts and integrity tests passed. The initial run used
verified, previously projected inputs, not a new download of the ZIPs.

## Private review checks

Keep the FDL dataset UUID stable across rebuilds. The private snapshot
uses conservative catalog settings (commercial use disabled, attribution
required, no share-alike asserted). These are review settings, not a
determination of the underlying statutory rights. Verify current Florida
Statutes §119.071(4)(d) and source suppression before distribution.
Protected home address information can include location coordinates.

The provenance test checks identifiers, ZIP format, credit, source URLs,
archive and projection digests, placement and agreement between geometry
and coordinate fields. It does not verify redactions or building accuracy.
