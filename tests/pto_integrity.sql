select county_code, source_id from {{ ref('pto_parcel_points') }}
group by all
having count(*) <> 1 or source_id is null or count(source_sha256) <> 1
    or count(provider) <> 1 or count(geometry) <> 1
    or count(house_number) <> 1 or count(street_name) <> 1
    or not bool_and(longitude between -88 and -79 and latitude between 24 and 32)
