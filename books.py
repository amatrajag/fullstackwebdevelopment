books = []

for book in range (3):
    name = input("Enter the book name: ")
    author = input("Enter the author: ")
    price = input("Enter the price: ")

    book = {"name": name,"author": author,"price": price}

    books.append(book)

print("Book Prices:")
for book in books:
    print({book['name']}, ":", {book['price']})