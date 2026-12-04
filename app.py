import os
from flask import Flask, abort, render_template, send_from_directory

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

app = Flask(
    __name__,
    template_folder=os.path.join(BASE_DIR, "templates"),
    static_folder=os.path.join(BASE_DIR, "static"),
)

HTML_PAGES = {"portfolio-details.html", "service-details.html", "starter-page.html"}


@app.route("/")
@app.route("/index.html")
def home():
    return render_template("index.html")


@app.route("/<path:page>")
def html_page(page):
    if page not in HTML_PAGES:
        abort(404)
    return render_template(page)


# Serves template asset links like href="assets/css/main.css"
@app.route("/assets/<path:filename>")
def template_assets(filename):
    assets_dir = os.path.join(BASE_DIR, "static", "assets")
    if os.path.isdir(assets_dir):
        return send_from_directory(assets_dir, filename)
    return send_from_directory(os.path.join(BASE_DIR, "static"), filename)


if __name__ == "__main__":
    app.run(debug=True)