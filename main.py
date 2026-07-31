"""
Simple FastAPI Hello World Application
This creates a basic API endpoint with a root endpoint that returns "Hello World"
"""

from fastapi import FastAPI
from fastapi import FastAPI, HTTPException
from pymongo import MongoClient
from pymongo.errors import PyMongoError


# Create FastAPI instance
app = FastAPI(
    title="Hello World API",
    description="A simple FastAPI application that displays Hello World",
    version="1.0.0"
)

# @app.get("/message")
# async def read_message():
#     return {"message": "Hello World"}


# Create a list of dictionaries to represent book store inventories

# book_store_inventory = [
#     {"id":1, "title": "Book 1", "author": "Author 1", "price": 10.99, "quantity": 5},
#     {"id":2, "title": "Book 2", "author": "Author 2", "price": 15.99, "quantity": 10},
#     {"id":3, "title": "Book 3", "author": "Author 3", "price": 19.99, "quantity": 15}
# ]
MONGO_URI = "mongodb://localhost:27017"
DB_NAME = "bookstore"
COLLECTION_NAME = "books_info"

def get_books_collection():
    try:
        client = MongoClient(MONGO_URI)
        db = client[DB_NAME]
        return db[COLLECTION_NAME]
    except PyMongoError as exc:
        raise HTTPException(status_code=500, detail=f"Data base connection failed: {exc}")

def normalize_book(book: dict):
    book.pop("_id", None)
    return book

def get_next_book_id(collection):
    last_book = collection.find_one(sort=[("id", -1)])
    if not last_book:
        return 1
    return int(last_book.get("id", 0)) + 1
    
@app.get("/books")
async def get_books():
    try:
        collection = get_books_collection()
        books = [normalize_book(book) for book in collection.find()]
        return {"books": books}
    except PyMongoError as exc:
        raise HTTPException(status_code=500, details=f"Failed to fetch books: {exc}")

@app.post("/books")
async def add_books(book: dict):
    try:
        collection = get_books_collection()

        if "id" not in book:
            book['id'] = get_next_book_id(collection)

        collection.insert_one(book)
        return {'message': 'Book added successfully', "book": normalize_book(book)}
    except PyMongoError as exc:
        raise HTTPException(status_code=500, detail=f"Failed to add book: {exc}")
# # 4 http methods: get, post, put, and delete
# # Run command: unvicorn main:app --reload
# # HTTP Status code: 200, 401, 400, 500

'''
Create an endpoint to get a specific book by its name/title
'''

@app.get ("/books/by-name/{book_name}")
async def get_book_by_name(book_name: str):
    try:
        collection = get_books_collection()
        book = collection.find_one({"title": book_name})
        if not book:
            raise HTTPEXCEPTION(status_code=404, detail=f"Book with name '{book_name}' not found")
        return {"book": normalize_book(book)}
    except PyMongoError as exc:
        raise HTTPException(status_code=500, detail=f"Failed to fetch book: {exc}")
'''
Create an endpoint to update a specific book in the dictionary
'''

@app.put("/books/{book_name}")
async def update_book(book_name: str, updated_book: dict):
    try:
        collection = get_books_collection()
        updated_book["title"] = book_name

        result = collection.replace_one({"title": book_name}, updated_book)
        if result.matched_count == 0:
            return{"message": "Book not found", "book_name": book_name}
        
        return{"message": "Book updated successfully", "book": normalize_book(updated_book)}
    except PyMongoError as exc:
        raise HTTPException(status_code=500, detail=f"Failed to update book: {exc}")

# CRUD Operations: Create, Read, Update, Delete 

'''
Create an endpoint to delete a specific book in the dictionary
'''

@app.delete("/books/{book_name}")
async def delete_book(book_name: str):
    try:
        collection = get_books_collection()
        book = collection.find_one({"title": book_name})
        if not book:
            return {"message": "Book not found", "book_name": book_name}

        collection.delete_one({"title": book_name})
        return {"message": "Book deleted successfully", "book": normalize_book(book)}
    except PyMongoError as exc:
        raise HTTPException(status_code=500, detail=f"Failed to delete book: {exc}")

# Run requirements.txt: pip install -r requirements.txt
# Run mongodb: brew services start mongodb-community@8.0
# Stop mongodb: brew services stop mongodb-community@8.0

print("Hello")