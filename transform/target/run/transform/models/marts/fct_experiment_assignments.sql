
  
    

  create  table "ab_simulator"."dbt"."fct_experiment_assignments__dbt_tmp"
  
  
    as
  
  (
    with sessions as (
    select
        user_id,
        variant,
        min(timestamp) as first_seen_at
    from "ab_simulator"."dbt"."stg_events"
    where event_type = 'session_start'
    group by user_id, variant
)

select * from sessions
  );
  