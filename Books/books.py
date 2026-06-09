from fastapi import Body, FastAPI

BOOKS = [
    {"title": "title one", "author": "author1", "category": "science"},
    {"title": "title two", "author": "author2", "category": "science"},
    {"title": "title three", "author": "author3", "category": "history"},
    {"title": "title four", "author": "author4", "category": "math"},
    {"title": "title five", "author": "author5", "category": "fiction"},
    {"title": "title six", "author": "author2", "category": "cooking"},
    {"title": "My Favorite Book", "author": "ME", "category": "cooking"},
]

# {"title": "My Best Seller", "author": "ME", "category": "romance"}

app = FastAPI()

@app.get("/")
async def first_api():
    return {"message": "HELP ME"}

@app.get("/books")
async def get_all_books():
    return BOOKS

# dynamic should come after static params because rest
# api calls are from top to bottom of the file
@app.get("/books/mybook")
async def read_all_books():
    return {"book_title": "My favorite book!"}

# @app.get("/books/{dynamic_param}")
# async def read_all_books(dynamic_param: str):
#     return {"dynamic_param": dynamic_param}

@app.get("/books/{book_title}")
async def get_specific_book(book_title: str):
    for book in BOOKS:
        if book.get("title").casefold() == book_title.casefold():
            return book
        

# query params do not go into the url
@app.get("/books/")
async def get_book_by_query(category: str):
    books_found = []
    for book in BOOKS:
        if book.get("category").casefold() == category.casefold():
            books_found.append(book)
    return books_found

@app.get("/books/byauthor/")
async def get_booy_by_author_query(book_author: str):
    books_found = []
    for book in BOOKS:
        if book.get("author").casefold() == book_author.casefold():
            books_found.append(book)
    return books_found

@app.get("/books/{book_author}/")
async def get_book_by_author_and_query(book_author: str, category: str):
    books_found = []
    for book in BOOKS:
        if book.get("author").casefold() == book_author.casefold() and \
            book.get("category").casefold() == category.casefold():
            books_found.append(book)
    return books_found

# {"title": "My Best Seller", "author": "ME", "category": "romance"}
@app.post("/books/create_book")
async def create_book(new_book=Body()):
    BOOKS.append(new_book)


# {"title": "title four", "author": "author4", "category": "science"}
@app.put("/books/update_book")
async def update_book(updated_book=Body()):
    for i in range(len(BOOKS)):
        if BOOKS[i].get("title").casefold() == updated_book.get("title").casefold():
            BOOKS[i] = updated_book


# {"title": "title five", "author": "author5", "category": "fiction"}
@app.delete("/books/delete_book/{book_title}")
async def delete_book(book_title: str):
    for i in range(len(BOOKS)):
        if BOOKS[i].get("title").casefold() == book_title.casefold():
            BOOKS.pop(i)
            break


####################################################
# ASSIGNMENT 1
####################################################
@app.get("/books/byauthor/{book_author}/")
async def get_book_by_author(book_author: str):
    books_found = []
    for book in BOOKS:
        if book.get("author").casefold() == book_author.casefold():
            books_found.append(book)
    return books_found

