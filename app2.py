from flask import Flask, jsonify, request
import os
import json

app = Flask(__name__)

DATA_FILE = "books.json"


def load_books():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as books:
        return json.load(books)


def save_book(new_book):
    with open(DATA_FILE, "w") as books:
        json.dump(new_book, books)


@app.route("/")
def home():
    return "ეს არის ჩვენი წიგნების მაღაზია"


@app.route("/books")
def all_books():
    books = load_books()
    return jsonify(books)


@app.route("/add_book", methods=['POST'])
def add_book():
    data = request.get_json()
    books = load_books()
    new_book = {
        "title": data.get("title"),
        "author": data.get("author"),
        "state": data.get("state"),
        "rate": data.get("rate") if "rate" in data else 0,
        "id": len(books) + 1
    }
    books.append(new_book)
    save_book(books)
    return jsonify(new_book)


@app.route("/books/<int:book_id>")
def get_book(book_id):
    books = load_books()
    for book in books:
        if book["id"] == book_id:
            return jsonify(book)
        return jsonify({"eroor": "წიგნი არ მოიძებნა"}), 404


@app.route("/delete/<int:book_id>", methods=['DELETE'])
def delete_book(book_id):
    books = load_books()

    for book in books:
        if book['id'] == book_id:
            books.remove(book)
            break
    save_book(books)
    return jsonify({"comment": "წიგნი წარმატებით წაიშალა"})


@app.route("/edit_book/<int:book_id>", methods=["PUT"])
def edit_book(book_id):
    books = load_books()
    update_data = request.json

    for book in books:
        if book['id'] == book_id:
            if 'title' in update_data:
                book['title'] = update_data['title']
            if 'author' in update_data:
                book['author'] = update_data['author']
            if 'state' in update_data:
                book['state'] = update_data['state']
            if 'rate' in update_data:
                book['rate'] = update_data['rate']
            save_book(books)

            return jsonify({"comment": "წიგნი წარმატებით შეიცვალა"})
    return jsonify({"ერორი": "თქვენს მიერ არჩეული წიგნი არ მოიხებნა"}), 404


app.run(debug=True)
