#this is the low tide proposal skeletons
import sqlite3
from flask import Flask , render_template,request,redirect,url_for
from requests import request,session
from werkzeug.security import generate_password_hash, check_password_hash
users = {
    "staff": generate_password_hash("bookworm")
}

app = Flask(__name__)
DATABASE = "lost_property.db"

def get_db():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


@app.route("/")
def home():
    return render_template("index.html")



@app.route("/booking")
def book():
    
    return render_template("booking.html")


@app.route("/report", methods=["GET", "POST"])
def report():
    if request.method == "POST":
        description = request.form.get("description")
        location = request.form.get("location")
        date_found = request.form.get("date_found")
        connection = get_db()
        connection.execute(
        "INSERT INTO items (description, location, date_found) VALUES (?, ?, ?)",
        (description, location, date_found),
        )
        connection.commit()
        connection.close()
        return redirect(url_for("items"))
    return render_template("report.html")





@app.route("/login", methods=["GET","POST"])
def login():
    if request.method == "POST":
        name = request.form["username"]
        pw   = request.form["password"]
        if name in users and check_password_hash(users[name], pw):
            session["user"] = name
            print("Wrong username or password")
            return redirect(url_for("home"))
    return render_template("login.html")



































app.run(debug=True)