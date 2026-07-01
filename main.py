import os
import random

from pymongo import MongoClient
from pymongo.database import Database


def get_database():
    db_password = os.getenv("DBPASSWORD")
    if not db_password:
        raise ValueError("Where is your pass? Check .env")

    client = MongoClient(f"mongodb+srv://vkatsel_db_admin:{db_password}@bookstorearchium.hynyi6w.mongodb.net/?appName=BookstoreArchium")
    return client.bookstore

def seed_database(db: Database):
    collection = db.books

    if collection.count_documents({}) > 0:
        print("Database is not empty. Skip generation.")
        return

    authors = [
        "Linus Torvalds",
        "Donald Knuth",
        "William Gibson",
        "Ada Lovelace",
        "Terry Pratchett",
        "Robert C. Martin"
    ]

    categories = [
        "Distributed Systems",
        "Data Engineering",
        "Artificial Intelligence",
        "Software Architecture",
        "Programming"
    ]

    books = []

    books.append({
        "title": "Clean Code",
        "author": "Robert C. Martin",
        "category": "Programming",
        "price": 35.0,
        "in_stock": True,
        "published_year": 2008,
        "rating": 4.8
    })

    for i in range(1, 30):
        books.append({
            "title": f"Protocol {i}: Architecture of Control",
            "author": random.choice(authors),
            "category": random.choice(categories),
            "price": round(random.uniform(45.0, 250.0), 2),
            "in_stock": random.choice([True, False]),
            "published_year": random.randint(2015, 2026),
            "rating": round(random.uniform(3.0, 5.0), 1)
        })

    result = collection.insert_many(books)
    print(f"Successfully inserted {len(result.inserted_ids)} documents.")

def perform_crud_ops(db: Database):
    collection = db.books

    print("\n" + "=" * 50)
    print("\n[CREATE] Adding 5 new instances...")

    additional_books = [
        {"title": "The Pragmatic Programmer", "author": "Andrew Hunt", "category": "Programming", "price": 42.0,
         "in_stock": True, "published_year": 1999, "rating": 4.9},
        {"title": "Designing Data-Intensive Applications", "author": "Martin Kleppmann", "category": "Data Engineering",
         "price": 55.0, "in_stock": False, "published_year": 2017, "rating": 4.8},
        {"title": "Neuromancer", "author": "William Gibson", "category": "Science Fiction", "price": 19.99,
         "in_stock": True, "published_year": 1984, "rating": 4.5},
        {"title": "System Design Interview", "author": "Alex Xu", "category": "Software Architecture", "price": 38.5,
         "in_stock": True, "published_year": 2020, "rating": 4.7},
        {"title": "Refactoring", "author": "Martin Fowler", "category": "Programming", "price": 47.0, "in_stock": True,
         "published_year": 2018, "rating": 4.6}
    ]
    collection.insert_many(additional_books)

    print("[CREATE] Added successfully")

    print("\n[READ] Data analysis")

    prog_books = list(collection.find({"category": "Programming"}))
    print(f"- In programming category: {len(prog_books)} books")

    post_2015 = list(collection.find({"published_year": {"$gt": 2015}}))
    print(f"- Published after 2015: {len(post_2015)} books")

    expensive_books = list(collection.find({"price": {"$gt": 40.0}}))
    print(f"- Ціна вища за $40: {len(expensive_books)}")

    in_stock_books = list(collection.find({"in_stock": True}))
    print(f"- Наразі в наявності: {len(in_stock_books)}")

    robert_books = list(collection.find({"author": "Robert C. Martin"}))
    print(f"- Авторства Robert C. Martin: {len(robert_books)}")

    top_rated = list(collection.find({"rating": {"$gt": 4.5}}))
    print(f"- Рейтинг вище 4.5: {len(top_rated)}")

    print("\n [UPDATE] Updating existing records...")

    collection.update_one({"title": "Clean Code"}, {"$set": {"price": 39.99}})

    collection.update_one({"title": "Neuromancer"}, {"$set": {"in_stock": False}})

    collection.update_one({"title": "Clean Code"}, {"$inc": {"rating": 0.1}})

    print("[UPDATE] Updated 3 records...")

    print("\n[DElETE] Deleting worst records...")

    worst_books = list(collection.find().sort("rating", 1).limit(2))
    ids = [book["_id"] for book in worst_books]

    delete_res = collection.delete_many({"_id" : {"$in" : ids}})
    print(f"[DELETE] Deleted {delete_res.deleted_count} books")

    print("=" * 50)

def show_aggregated_report(db: Database):
    collection = db.books

    print("\n" + "=" * 50)
    print("REPORT ")
    print("=" * 50)

    print("1. Average price by category")
    pipe_avg_price = [
        {
            "$group": {
                "_id":"$category",
                "average_price":{"$avg": "$price"},
                "count": {"$sum": 1},
                "average_rating":{"$avg":"$rating"}
            }
        }
    ]

    for res in collection.aggregate(pipe_avg_price):
        print(f"Категорія: {res['_id']}")
        print(f"  - Кількість екземплярів: {res['count']}")
        print(f"  - Середня вартість:      ${res['average_price']:.2f}")
        print(f"  - Середній рейтинг:      {res['average_rating']:.1f}\n")

    pipe_top_expensive = [
        {"$sort" : {"price": -1}},
        {"$limit":5},
        {"$project": {"_id": 0, "title": 1, "price": 1}}
    ]

    for res in collection.aggregate(pipe_top_expensive):
        print(f"{res['title']} => ${res['price']}")

def run_optimization_exp(db: Database):
    collection = db.books

    query = {"category": "Programming", "published_year": {"$gte": 2020}}

    print("\n" + "=" * 50)
    print("Optimization Report")
    print("=" * 50)

    print("\nQuery without index")

    explain_before = db.command(
        "explain",
        {"find": "books", "filter": query},
        verbosity="executionStats"
    )

    stats_before = explain_before["executionStats"]
    stage_before = stats_before["executionStages"]["stage"]

    print(f"Exec time: {stats_before['executionTimeMillis']} ms")
    print(f"Total docs scanned: {stats_before['totalDocsExamined']}")
    print(f"Scan type: {stage_before}")

    print("\nCreating index...")
    collection.create_index([("category", 1), ("published_year", 1)])

    print("\nQuery after index")

    explain_after = db.command(
        "explain",
        {"find": "books", "filter": query},
        verbosity="executionStats"
    )

    stats_after = explain_after["executionStats"]
    stage_after_main = stats_after["executionStages"]["stage"]
    stage_after_child = stats_after["executionStages"].get("inputStage", {}).get("stage", "N/A")

    print(f"Exec time: {stats_after['executionTimeMillis']} ms")
    print(f"Total docs scanned: {stats_after['totalDocsExamined']}")
    print(f"Scan Type: {stage_after_main} => {stage_after_child}")


if __name__ == "__main__":
    db_instance = get_database()
    # seed_database(db_instance)
    # show_aggregated_report(db_instance)
    run_optimization_exp(db_instance)









