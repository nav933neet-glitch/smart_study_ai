from flask import Flask, render_template, request, redirect, jsonify
import sqlite3

app = Flask(__name__)


def create_table():
    
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT,
            email TEXT,
            password TEXT
        )
    """)
    conn.commit()
    conn.close()

create_table()


@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        username = request.form["username"]
        email = request.form["email"]
        password = request.form["password"]
        confirm_password = request.form["confirm_password"]

        if password != confirm_password:
            return "Passwords do not match"
        
        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO users (username, email, password) VALUES (?, ?, ?)",
            (username, email, password)
        )
        conn.commit()
        conn.close()
        return redirect("/")
    return render_template("register.html")


@app.route("/", methods=['GET', 'POST'])
def login():
    
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]
        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE email=?", (email,))
        user = cursor.fetchone()
        conn.close()
        if user[2] and user[3] == password:
            return redirect("/dashboard")
        return "Invalid email or password."
    return render_template("login.html")


@app.route("/dashboard")
def dashboard():
    
    return render_template("dashboard.html")

@app.route("/study", methods=["POST"])
def study():

    data = request.get_json()

    question = data["question"]
    length = data["length"]

    print("Question:", question)
    print("Length:", length)

    return jsonify({
        "answer": f"You asked: {question}<br><br>Length: {length}"
    })

@app.route("/test")
def test():
    return "Not avilable."

@app.route("/communication")
def communication():
    return "Comming soon."

if __name__ == "__main__":
    app.run(debug=True)