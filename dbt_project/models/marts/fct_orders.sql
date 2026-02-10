-- Creates the Fact Table for the Star Schema (Dimensional Modeling)
with sales as (
    select * from {{ ref('stg_sales') }}
)

select
    order_id,
    customer_id,
    amount,
    order_date,
    current_timestamp() as load_timestamp
from sales