from flask import Flask

app = Flask(__name__)

# --- Task 1: Square of an integer ---
@app.route("/square/<int:number>")
def square(number):
    return f"The square of {number} is {number * number}"


# --- Task 2: Return server status as JSON ---
@app.route("/api/status")
def api_status():
    return {
        "status": "active",
        "uptime": "24h",
        "version": 1.0
    }


# --- Task 3: Add two integers from URL ---
@app.route("/add/<int:num1>/<int:num2>")
def add(num1, num2):
    return f"{num1} + {num2} = {num1 + num2}"


if __name__ == "__main__":
    app.run(debug=True)