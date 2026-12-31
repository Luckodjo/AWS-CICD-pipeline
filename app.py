from flask import Flask
app = Flask(__name__)

# menu = [...] A list of dishes, each with a name and a price
menu = [
    { "name" : "macaroni cheese", "price" : 12.50},
    { "name" : "spring roll", "price" : 15.99},
    { "name" : "meatpie", "price" : 21.50},
]

@app.route("/") # @app.route("/") Runs the function below it when someone visits the home page
def show_menu():
    items = ""
    # for dish in menu:	Repeats the indented line once for each dish
    for dish in menu:
        items += f"<li>{dish['name']}: ${dish['price']:.2f}</li>" # :.2f	Shows the price with two decimals
    return f"<h1>Josie's Bites</h1><ul>{items}</ul>"              #return	Sends the finished page to the browser