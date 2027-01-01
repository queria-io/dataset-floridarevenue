{{ config(materialized='ephemeral') }}
select regexp_extract(filename, 'florida-([0-9]{5})[.]parquet$', 1) as county_code,
       id, house, street, county, city, zip, lng, lat, provider
from read_parquet('data/florida-*.parquet', filename=true)
