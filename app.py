import json

from flask import Flask, render_template, jsonify, request

app = Flask(__name__)



@app.route("/info")
def info():
    return {"name": "Fedor", "city": "Saint-P"}


if __name__ == "__main__":

    app.run(port=5001)
