from fastapi import Query, Path, FastAPI, HTTPException
from Books.BookRequest import BookRequest
from Books.Book import Book
from starlette import status

app = FastAPI()

BOOKS = [
    Book(1, "computer science pro", "codingwithroby", "a very nice book!", 2001, 5),
    Book(2, "be fast with fastapi", "codingwithroby", "a very great book!",2002, 5),
    Book(3, "master endpoints", "codingwithroby", "an awesome book!",2034, 5),
    Book(4, "HP1", "Author 1", "Book Description",2005, 2),
    Book(5, "HP2", "Author 2", "Book Description",2034, 3),
    Book(6, "HP3", "Author 3", "Book Description",2002342, 4),
]

@app.get("/books", status_code=status.HTTP_200_OK)
async def read_all_books():
    return BOOKS

@app.get("/books/{book_id}", status_code=status.HTTP_200_OK)
async def read_book(book_id: int = Path(gt=0)):
    for book in BOOKS:
        if book.id == book_id:
            return book
    raise HTTPException(status_code=404, detail="Item not found")


@app.get("/books/", status_code=status.HTTP_200_OK)
async def read_book(book_rating: int = Query(gt=0, lt=6)):
    books = []
    for book in BOOKS:
        if book.rating == book_rating:
            books.append(book)
    return books

@app.get("/books/publish_date/", status_code=status.HTTP_200_OK)
async def read_book_by_publish_date(publish_date: int = Query(gt=1600, lt=2999)):
    books = []
    for book in BOOKS:
        if book.publish_date == publish_date:
            books.append(book)
    return books

@app.post("/create-book", status_code=status.HTTP_201_CREATED)
async def create_book(book_request: BookRequest):
    new_book = Book(**book_request.model_dump())
    BOOKS.append(set_book_id(new_book))

@app.put("/books/update-book/", status_code=status.HTTP_204_NO_CONTENT)
async def update_book(book: BookRequest):
    for i in range(len(BOOKS)):
        if BOOKS[i].id == book.id:
            BOOKS[i] = book
            return
            #raise HTTPException(status_code=204, detail="Item udpated")
    raise HTTPException(status_code=404, detail="Item not found")

@app.delete("/books/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_book(book_id: int = Path(gt=0)):
    book_deleted = False
    for i in range(len(BOOKS)):
        if BOOKS[i].id == book_id:
            BOOKS.pop(i)
            book_deleted = True
            break
    if not book_deleted:
        raise HTTPException(status_code=404, detail="Item not found")



def set_book_id(book: Book):
    # if len(BOOKS) > 0:
    #     book.id = BOOKS[-1].id + 1
    # else:
    #     book.id = 1
    book.id = 1 if len(BOOKS) == 0 else BOOKS[-1].id + 1
    return book