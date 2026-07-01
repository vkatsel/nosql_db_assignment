# MongoDB Query Optimization Report

## 1. Execution Statistics
Based on the execution plans extracted from the database, I observed the following metrics:

**Before Indexing:**
* **Execution Time:** 0 ms
* **Documents Scanned:** 30
* **Scan Type:** COLLSCAN

**After Indexing:**
* **Execution Time:** 1 ms
* **Documents Scanned:** 3
* **Scan Type:** FETCH -> IXSCAN

## 3. Analysis: COLLSCAN vs. IXSCAN
**COLLSCAN (Collection Scan):** Without an index, the database performed a Collection Scan. This means MongoDB had to load and examine every single document in the collection just to find the few that matched the criteria. In a real-world scenario with millions of records, this approach causes high CPU and memory overload.

**IXSCAN (Index Scan):** After creating a compound index on `{ category: 1, published_year: 1 }`, the database utilized an Index Scan. Instead of checking every book, MongoDB traversed a highly optimized B-Tree data structure to locate the exact matches instantly. The `FETCH` stage simply retrieved the 3 specific documents from the disk.

## 4. Conclusion on Performance
At first glance, the execution time appears to have slightly increased from 0 ms to 1 ms, however, it is caused because of having only 30 documents. On the larger scale the index would improve the performance of the query.

 The index also reduced the number of examined documents from 30 to exactly 3. This proves the query is now perfectly optimized. 