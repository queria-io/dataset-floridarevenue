with expected(county_code, n) as (values
    ('12005',117556),
    ('12011',596247),
    ('12021',213594),
    ('12031',372158),
    ('12039',18745),
    ('12043',6972),
    ('12049',10142),
    ('12067',3882),
    ('12073',100172),
    ('12075',13921),
    ('12077',3049),
    ('12093',26900),
    ('12113',73977),
    ('12121',17873)
), observed as (select county_code,count(*) as actual from {{ ref('pto_parcel_points') }} group by 1)
select * from expected full join observed using(county_code) where actual is distinct from n
