
  
    

  create  table "ab_simulator"."dbt"."mart_experiment_results__dbt_tmp"
  
  
    as
  
  (
    select
    variant,
    count(*) as total_users,
    sum(case when converted then 1 else 0 end) as conversions,
    round(sum(case when converted then 1 else 0 end)::numeric / count(*), 4) as conversion_rate
from "ab_simulator"."dbt"."fct_conversions"
group by variant
  );
  