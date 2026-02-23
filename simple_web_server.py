import sys
import html
from flask import Flask, request

app = Flask(__name__)


@app.get("/")
def home():
    page = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Simple Java Webpage</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            max-width: 520px;
            margin: 40px auto;
            padding: 0 12px;
            line-height: 1.5;
        }
        input, button {
            padding: 8px;
            font-size: 14px;
        }
    </style>
</head>
<body>
    <h1>Simple Python Backend Demo</h1>
    <p>Enter your name and submit. Python backend handles the request.</p>

    <form action="/greet" method="get">
        <label for="name">Name:</label>
        <input id="name" name="name" type="text" placeholder="Your name" />
        <button type="submit">Greet</button>
    </form>
</body>
</html>
"""
    return page, 200, {"Content-Type": "text/html; charset=utf-8"}


@app.get("/greet")
def greet_page():
    name = request.args.get("name", "Guest").strip() or "Guest"
    safe_name = html.escape(name, quote=True)
    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Greeting</title>
</head>
<body>
    <h1>Hello, {safe_name}!</h1>
    <a href="/"><button type="button">Go back</button></a>
</body>
</html>
"""
    return page, 200, {"Content-Type": "text/html; charset=utf-8"}


def main():
    app.run(host="0.0.0.0", port=80)


if __name__ == "__main__":
    main()
