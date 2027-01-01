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

## Manual Queria build

Only a manual run on main can use the shared workflow. The job requests a
private catalog and checks its visibility before downloading any projection.
Merging a pull request does not upload a dataset. Never pass signed URLs as
workflow inputs, commit them or print them to a terminal.

From a reviewed checkout of main with GitHub CLI access to Actions secrets
and R2 read access (R2_ENDPOINT, R2_ACCESS_KEY_ID, R2_SECRET_ACCESS_KEY),
run the following in a trusted shell. The first command replaces PTO_INPUTS
with links to the pinned objects valid for one hour. It does not send R2
signing credentials to GitHub. Start the build promptly.

```sh
uv run --no-project --with boto3==1.45.11 python sign_inputs.py
gh workflow run sync.yml --ref main -f approved=true
```

After the run, delete the expired input bundle with
`gh secret delete PTO_INPUTS --repo queria-io/dataset-floridarevenue`.
Check the catalog count against inventory.json. For this snapshot the
expected counts are 1,575,188 rows, 14 counties and 14 archive hashes.

## Distribution review

The [Florida Department of Revenue](https://www.floridarevenue.com/property/Pages/DataPortal_RequestAssessmentRollGISData.aspx)
describes confidentiality exclusions and immediate GIS downloads. Its
statement about tax rolls alone cannot verify every historical GIS file.
[Florida Statutes §119.071(4)(d)](https://www.flsenate.gov/Laws/Statutes/2026/119.071)
distinguishes public property identifiers from an association with
protected personal information in county records. This projection excludes
owner names and mailing contacts. Do not join it to identify protected owners.

In [Microdecisions v. Skinner](https://2dca.flcourts.gov/content/download/248128/opinion/2D03-3346.pdf)
the court rejected the Collier County property appraiser's copyright claim
over the public GIS maps at issue. This supports reuse of public parcel facts.
Before enabling bulk commercial distribution, check for separate rights or
notices in each original archive and current corrections to the 2026Ppar
release. The projection hashes verify integrity, not these source conditions.
