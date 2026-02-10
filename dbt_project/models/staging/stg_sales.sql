with source as (
    select * from {{ source('raw_data', 'sales_json') }}
),

renamed as (
    select
        v:order_id::integer as order_id,
        v:customer_id::integer as customer_id,
        v:amount::float as amount,
        v:order_date::timestamp as order_date
    from source
)

select * from renamed