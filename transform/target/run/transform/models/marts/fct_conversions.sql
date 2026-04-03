
  
    

  create  table "ab_simulator"."public"."fct_conversions__dbt_tmp"
  
  
    as
  
  (
    with conversions as (
    select
        user_id,
        timestamp as converted_at,
        (properties->>'order_value')::numeric as order_value
    from "ab_simulator"."public"."stg_events"
    where event_type = 'checkout_complete'
)

select
    a.user_id,
    a.variant,
    a.first_seen_at,
    case when c.user_id is not null then true else false end as converted,
    c.order_value
from "ab_simulator"."public"."fct_experiment_assignments" a
left join conversions c on a.user_id = c.user_id
  );
  