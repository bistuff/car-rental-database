create table vehicles(
price decimal(10,2) check(price>0),
     vehicle_id INT PRIMARY KEY,
     availability_status enum not null default 'available'
        check(availability_status in ('available,'reserved',sold,'unavailable'),
year int check (year in>1980),
km_of_drive int
)






