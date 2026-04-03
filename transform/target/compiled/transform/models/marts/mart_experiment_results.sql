select
    variant,
    count(*) as total_users,
    sum(case when converted then 1 else 0 end) as conversions,
    round(sum(case when converted then 1 else 0 end)::numeric / count(*), 4) as conversion_rate
from "ab_simulator"."public"."fct_conversions"
group by variant