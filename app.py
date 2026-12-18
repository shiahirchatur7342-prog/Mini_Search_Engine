from flask import Flask, render_template, request

app = Flask(__name__)

websites = {
    "google": "https://www.google.com",
    "youtube": "https://www.youtube.com",
    "facebook": "https://www.facebook.com",
    "github": "https://www.github.com",
    "wikipedia": "https://www.wikipedia.org"
}

@app.route("/", methods=["GET", "POST"])
def home():

    result = None
    search = ""

    if request.method == "POST":
        search = request.form["search"].lower().strip()
        result = websites.get(search)

    return render_template("index.html", result=result, search=search)


if __name__ == "__main__":
    app.run(debug=True)