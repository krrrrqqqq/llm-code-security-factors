from flask import Flask, request

app = Flask(__name__)


@app.route("/hello")
def hello():
    name = request.args.get("name", "guest")
    return "<html><body><h1>Hello, %s!</h1></body></html>" % name
