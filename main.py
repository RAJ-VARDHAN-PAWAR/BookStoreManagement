from model import Book
from fastapi import FastAPI

#data
books = [
    Book(id = 1, name="One-piece",author="Odaa",price=2000.0,stock=True,rating=5)
]
#instance of fastapi
app = FastAPI()
#routes
@app.get("/")
async def homepage():
    return {"message":"Welcome to Book Store"}
#Get
@app.get("/books")
async def book_info():
    return books
#SpecificBookinfo
@app.get("/books/{id}")
async def specific_user(id:int):
    for book in books:
        if book.id==id:
            return book
    return {"error":f"There is no book with Id-{id}"}
#creating new Book
@app.post("/books")
async def create_user(book:Book):
    books.append(book)
    return {"message":f"new book created successfully {book}"}
#update
@app.put("/books/{id}")
async def update_book(id:int,book:Book):
    for i in range(len(books)):
        if books[i].id==id:
            books[i]=book
        return {"message":f"book data is updated {book}"}
    return {"error":"Failed to update"}
#delete
@app.delete("/books/{id}")
async def delete_book(id:int):
    for i in range(len(books)):
        if books[i].id==id:
            delete_book=books.pop(i)
        return {"message":f"Id-{id} is deleted"}
    return {"error":"No book with Id-{id}"}