from flask import Flask
app = Flask(__name__)
menu = [
    { "name" : "macaroni cheese", "price" : 12.50},
    { "name" : "spring roll", "price" : 15.99},
    { "name" : "meatpie", "price" : 21.50},
]

@app.route("/")
def show_menu():
    items = ""
    for dish in menu:
        items += f"<li>{dish['name']}: ${dish['price']:.2f}</li>"
    return f"<h1>Josie's Bites</h1><ul>{items}</ul>"