## Task 1
```
➜MSET product:1:name "Clean Architecture" product:1:price 45 product:1:category "Programming"
OK

➜MGET product:1:name product:1:price product:1:category
Clean Architecture, 45, Programming
```

## Task 2
```
➜HSET product:2 name "Neurobook" price 20 category "fiction" stock 100
4

➜HGETALL product:2
category, fiction, stock, 100, name, Neurobook, price, 20
```

## Task 3
```
➜LPUSH recent_orders 1001 1002 1003 1004 1005 1006 1007 1008 1009 1010
10

➜LRANGE recent_orders 0 -1
1010, 1009, 1008, 1007, 1006, 1005, 1004, 1003, 1002, 1001

➜LRANGE recent_orders 0 2
1010, 1009, 1008
```

## Task 4
```
➜ SADD product_tags "database" "nosql" "redis" "caching" "architecture" "backend" "performance" "memory"
8

➜SADD product_tags "redis"
0

➜SISMEMBER product_tags "architecture"
1
```

## Task 5
```
➜TTL featured_product
50

➜SET cache:product:1001 '{"title":"Clean Code","price":35,"stock":true}' EX 120
OK

➜GET cache:product:1001
{"title":"Clean Code","price":35,"stock":true}

➜TTL cache:product:1001
99
```

## Task 6
```
➜ZADD sales_leaderboard 150 "Clean Code" 80 "Neuromancer" 350 "Protocol 1" 210 "System Design" 95 "Refactoring"
5

➜ZREVRANGE sales_leaderboard 0 -1 WITHSCORES
Protocol 1, 350, System Design, 210, Clean Code, 150, Refactoring, 95, Neuromancer, 80

➜ZREVRANGE sales_leaderboard 0 0 WITHSCORES
Protocol 1, 350
```