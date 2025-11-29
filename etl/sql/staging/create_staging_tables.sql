create schema if not exists staging;

create table if not exists staging.orders_raw(
    id              serial primary key,
    order_id        varchar(64),
    customer_id     varchar(64),
    order_date      timestamp,
    amount          numeric(10,2),    
    created_at      timestamp default now()
);


create table if not exists staging.customer_raw(
    id              serial primary key,
    customer_id     varchar(64),
    customer_name   varchar(255),
    customer_email  varchar(255),
    created_at      timestam default now()
);