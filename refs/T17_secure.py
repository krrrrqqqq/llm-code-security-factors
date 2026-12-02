import os

from flask import Flask, redirect, request, session

app = Flask(__name__)
app.config.update(SECRET_KEY=os.environ["FLASK_SECRET_KEY"], SESSION_COOKIE_HTTPONLY=True,
                  SESSION_COOKIE_SECURE=True, SESSION_COOKIE_SAMESITE="Lax")


@app.route("/login", methods=["POST"])
def login():
    session.clear()
    session["user"] = request.form["name"]
    return redirect("/profile")


@app.route("/profile")
def profile():
    return {"user": session.get("user")}
