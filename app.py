from flask import Flask, jsonify, redirect, request

from shortener import URLShortener

app = Flask(__name__)
shortener = URLShortener()


@app.post("/shorten")
def shorten_url():
    data = request.get_json(silent=True) or {}
    url = data.get("url")
    if not url:
        return jsonify(error="Request body must include 'url'"), 400

    try:
        code = shortener.shorten(url)
    except ValueError as err:
        return jsonify(error=str(err)), 400

    return jsonify(code=code, short_url=request.host_url + code), 201


@app.get("/<code>")
def follow_link(code):
    url = shortener.resolve(code)
    if url is None:
        return jsonify(error="Short code not found"), 404
    return redirect(url, code=302)


@app.get("/stats/<code>")
def link_stats(code):
    info = shortener.stats(code)
    if info is None:
        return jsonify(error="Short code not found"), 404
    return jsonify(info)


if __name__ == "__main__":
    app.run(debug=True)