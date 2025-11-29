insert into analytics.customer_clean(
    customer_id,
    customer_name,
    customer_email
)
SELECT
    customer_id,
    initcap(customer_name),
    lower(customer_email)
FROM
    staging.customers_raw