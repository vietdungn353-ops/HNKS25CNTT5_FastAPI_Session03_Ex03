from fastapi import FastAPI

app = FastAPI()

book_list = [
  {
    "id": 1,
    "title": "Python Cơ Bản",
    "author": "Nguyen Van A",
    "category": "programming",
    "year": 2021,
    "is_available": True
  },
  {
    "id": 2,
    "title": "FastAPI Basic",
    "author": "Tran Thi B",
    "category": "web",
    "year": 2023,
    "is_available": True
  },
  {
    "id": 3,
    "title": "Learning JavaScript",
    "author": "Le Van C",
    "category": "web",
    "year": 2022,
    "is_available": False
  },
  {
    "id": 4,
    "title": "Data Structures",
    "author": "Pham Thi D",
    "category": "computer science",
    "year": 2020,
    "is_available": True
  },
  {
    "id": 5,
    "title": "Machine Learning Basics",
    "author": "Hoang Van E",
    "category": "AI",
    "year": 2024,
    "is_available": True
  },
  {
    "id": 6,
    "title": "FastAPI Advanced",
    "author": "Nguyen Van F",
    "category": "web",
    "year": 2025,
    "is_available": False
  },
  {
    "id": 7,
    "title": "SQL Fundamentals",
    "author": "Tran Van G",
    "category": "database",
    "year": 2019,
    "is_available": True
  },
  {
    "id": 8,
    "title": "Docker for Developers",
    "author": "Le Thi H",
    "category": "devops",
    "year": 2023,
    "is_available": True
  }
]

@app.get("/books/statistics")
def statistics_book():
    total_books = len(book_list)
    available_books = 0
    borrowed_books = 0
    for book in book_list:
        if book["is_available"]:
            available_books += 1
            continue
        borrowed_books += 1
    return {
        "total_books": total_books,
        "available_books": available_books,
        "borrowed_books": borrowed_books
    }

@app.get("/books/categories")
def list_categories():
    categories = list(set(book["category"] for book in book_list))
    return categories

@app.get("/books/latest")
def max_year():
    max_year_book = max(book_list, key=lambda book:book["year"], default=0)
    if max_year_book == 0:
        return {
            "message": "No books available"
        }
    return max_year_book