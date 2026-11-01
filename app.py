from flask import Flask, render_template

app = Flask(__name__, template_folder="templates/")

@app.route("/")
def index():
    project_name = "Personal Finance Tracker API"
    description = (
        "RESTful backend service built with Flask, PostgreSQL, and SQLAlchemy "
        "that lets users track income and expenses, organize transactions into categories, "
        "and analyze where their money goes."
    )
    return render_template("index.html", project_name=project_name, description=description)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=True)