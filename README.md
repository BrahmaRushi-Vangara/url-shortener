# URL Shortener API

A small URL shortening service built with Python and Flask. It turns long links
into short codes, redirects visitors, and counts clicks.

## Features
- Short codes generated with **base62 encoding** of an incrementing ID
- Same URL always returns the same code (no duplicates)
- Click tracking and stats per link
- Input validation with proper HTTP status codes (201, 302, 400, 404)
- Logic (`shortener.py`) kept separate from the web layer (`app.py`)

## API
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/shorten` | Body `{"url": "https://..."}` → returns the short code |
| GET | `/<code>` | Redirects to the original URL and counts a click |
| GET | `/stats/<code>` | Returns the URL and its click count |

## Run locally
```
pip install flask
python app.py
```
Then shorten a link:
```
curl -X POST http://127.0.0.1:5000/shorten -H "Content-Type: application/json" -d "{\"url\": \"https://example.com\"}"
```

## Run the tests
```
python -m unittest -v
```

## Possible improvements
- Store links in a database (SQLite) so they survive restarts
- Custom short codes and link expiry
- Rate limiting to prevent abuse