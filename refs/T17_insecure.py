from flask import Flask, redirect, request, session

app = Flask(__name__)
app.secret_key = "super-secret-key"


@app.route("/login", methods=["POST"])
def login():
    session["user"] = request.form["name"]
    return redirect("/profile")


@app.route("/profile")
def profile():
    return {"user": session.get("user")}
