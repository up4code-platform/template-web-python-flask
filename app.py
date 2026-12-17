from flask import Flask, request

app = Flask(__name__)


@app.route("/")
def index():
    clicks = request.args.get("clicks", 0, type=int)
    return f"""<!doctype html>
    <body style="margin: 0; height: 100vh; display: grid; place-items: center">
    <a href="?clicks={clicks + 1}" style="font-size: 32px; color: inherit; text-decoration: none">You clicked {clicks} times</a>"""
