
  create view "ab_simulator"."public"."stg_events__dbt_tmp"
    
    
  as (
    with source as (
    select
        event_id,
        user_id,
        event_type,
        variant,
        timestamp,
        properties
    from public.raw_events
)

select * from source
  );