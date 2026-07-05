from flask import Flask

Books_data = {
    1: "Python for beginners",
    2: "Learning flask",
    3: "ML with Python"
}

app = Flask(__name__)

@app.route('/')
def hello():
    return "Hello World!"
    
@app.route('/books/<int:book_id>')
def book_details(book_id):
    return Books_data.get(book_id, "Book not found")

@app.route('/author')
def author():
    return "Author - Kelvin Ordu"

if __name__ == '__main__':
    app.run(debug=True)