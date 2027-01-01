{{ config(materialized='ephemeral') }}
select county_code, id as source_id, house as house_number, street as street_name,
       county as county_name, city as situs_city, zip as postal_code,
       lng as longitude, lat as latitude, st_point(lng,lat) as geometry,
       'Parcel center' as placement, provider,
       revision, source_url, source_sha256, projection_sha256
from {{ ref('raw_pto_parcel_points') }}
left join {{ ref('raw_pto_sources') }} using (county_code)
