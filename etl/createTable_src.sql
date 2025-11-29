-- create table orders_raw (
-- 	id serial primary key,
-- 	customer_name text,
-- 	product text,
-- 	quantity int,
-- 	unit_price numeric(10, 2),
-- 	status text,
-- 	created_at timestamp default now()
-- )

select * from orders_raw

insert into orders_raw (customer_name, product, quantity, unit_price, status) values
('Alice', 	'Laptop', 	1, 	1200.00,    'Completed'),
('Bob', 	'Mouse',  	3, 	15.50, 	      'Pending'),
('Charlie', 'KeyBoard', 2, 	65.00,      'Completed'),
('Danny', 	'Monitor', 	2, 	250.00,     'Completed'),
('Elvis', 	'PC Case', 	1, 	300.00,       'Pending'),
('Frank', 	'MotherBoard', 	1, 1600.00, 'Completed'),
('Frank', 	'VideoCard', 	1, 2500.00,   'Pending'),
('Frank', 	'Monitor', 		2, 500.00,    'Pending')