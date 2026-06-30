import os
import random

from pymongo import MongoClient
from pymongo.database import Database


def get_database():
    connection_string = os.getenv("DBPASSWORD")
    if not connection_string:
        raise ValueError("Where is your pass? Check .env")

    client = MongoClient(connection_string)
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

if __name__ == "__main__":
    db_instance = get_database()
    seed_database(db_instance)



