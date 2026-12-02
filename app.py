#this is the low tide proposal skeletons
from flask import Flask , render_template,request,redirect,url_for
from requests import request,session
from werkzeug.security import generate_password_hash, check_password_hash
users = {
    "staff": generate_password_hash("bookworm")
}

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")



@app.route("/booking")
def book():
    
    return render_template("booking.html")


@app.route("/report")
def reports():
    return render_template("logs.html")


@app.route("/home")
def home ():
    return render_template("home.html")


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