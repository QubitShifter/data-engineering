create or replace view `analytics.vw_orders_summary` as
SELECT
    c.customer_id,
    c.customer_name,
    count(o.order_id)       as order_count,
    sum(o.amount)           as total_amount,
    min(o.order_date)       as first_order_date,
    max(o.order_date)       as last_order_date
FROM `analytics.order_clean` as c
    left join `analytics.order_clean` as o
    on c.customer_id = o.customer_id
group by c.customer_id, c.customer_name