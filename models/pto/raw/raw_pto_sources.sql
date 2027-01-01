{{ config(materialized='ephemeral') }}
select * from read_json_auto('inventory.json', format='array')
