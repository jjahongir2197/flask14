from flask import Flask, render_template, request

app = Flask(__name__)

products = [
    "Laptop",
    "Phone",
    "Keyboard",
    "Mouse",
    "Monitor"
]

@app.route("/", methods=["GET", "POST"])
def search():

    result = []

    if request.method == "POST":

        keyword = request.form["keyword"]

        for product in products:

            if keyword.lower() in product.lower():
                result.append(product)

    return render_template(
        "index.html",
        result=result
    )

if __name__ == "__main__":
    app.run(debug=True)
