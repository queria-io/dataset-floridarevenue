with inventory as (
    select * from read_json_auto('inventory.json', format='array')
)
select p.county_code, count(*) as invalid_rows
from {{ ref('pto_parcel_points') }} p
left join inventory i using (county_code)
where i.county_code is null
   or p.source_url is distinct from i.source_url
   or p.source_sha256 is distinct from i.source_sha256
   or p.projection_sha256 is distinct from i.projection_sha256
   or p.revision is distinct from i.revision
   or not coalesce(regexp_full_match(p.source_id, 'FLDOR:' || i.revision || ':[0-9]+:[0-9]+'), false)
   or p.provider is distinct from 'Florida Department of Revenue / ' || p.county_name || ' County Property Appraiser'
   or not coalesce(regexp_full_match(p.postal_code, '3[0-4][0-9]{3}'), false)
   or p.placement is distinct from 'Parcel center'
   or st_x(p.geometry) is distinct from p.longitude
   or st_y(p.geometry) is distinct from p.latitude
group by 1
