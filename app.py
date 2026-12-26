
from flask import Flask, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        name = request.form["name"]
        return f"<h1>Hello, {name}!</h1>"

    return """
    <h1>Welcome to My Cloud App</h1>
    <form method="POST">
        <input type="text" name="name"
        placeholder="Enter your name" required>
        <button type="submit">Submit</button>
    </form>
    """
