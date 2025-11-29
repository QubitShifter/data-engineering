ibsert into analytics.order_clean(
    order_id,
    customer_id,
    order_date,
    amount,
    status
)

SELECT
   order_id,
   customer_id,
   order_date::timestamp,
   amount,
   upper(status) as status
FROM
    staging.orders_raw