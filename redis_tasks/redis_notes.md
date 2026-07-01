# Redis Caching Notes

## 1. Why Cache?
Instead of hitting the slow disk every single time, caching puts data directly in RAM. 
* **Speed:** Drops latency down to microseconds.
* **DB Protection:** Saves the main database from dying during traffic spikes.
* **Efficiency:** We compute heavy aggregations once, put them in Redis, and serve them until the TTL expires.

## 2. What We Used Here
* **Strings & Hashes:** Perfect for basic caching like user sessions or object properties.
* **Lists:** Handled chronological data using `LPUSH` / `LRANGE`.
* **Sets:** Great for unique item tags. Checking membership is O(1), which is lightning fast.
* **Sorted Sets (Z-sets):** Handled the leaderboard. It automatically ranks items by score in memory, so we don't have to kill the main DB with heavy `ORDER BY` queries.