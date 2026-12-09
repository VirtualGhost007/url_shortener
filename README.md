# URL Shortener API

A RESTful URL shortener service built with FastAPI, SQLAlchemy 2.0, and Pydantic v2. Supports automatic URL deduplication, click tracking, environment-based configuration, and an isolated in-memory test suite.

## Features

- **Short Link Generation:** Generates URL-safe short codes via Python's `secrets` module with collision retry handling.
- **URL Deduplication:** Returns `201 Created` for new URLs and `200 OK` with the existing short link when a duplicate URL is submitted.
- **Redirection & Click Analytics:** Redirects visitors with `302 Found` and increments per-link visit counters.
- **Link Management:** Inspect all links, query stats by short code, or delete links (`204 No Content`).
- **Environment Configuration:** Uses `pydantic-settings` to configure the database connection via `.env`.
- **Isolated Testing:** Full integration test suite using `pytest`, `TestClient`, and an in-memory SQLite database (`StaticPool`).

## Tech Stack

- **Framework:** FastAPI
- **ORM & Database:** SQLAlchemy 2.0, SQLite
- **Validation & Settings:** Pydantic v2, `pydantic-settings`
- **Testing:** Pytest, `httpx`

## Project Structure

```text
url_shortener/
├── main.py              # FastAPI application and route handlers
├── database.py          # SQLAlchemy engine, session factory, and get_db dependency
├── models.py            # SQLAlchemy ORM Link model
├── schemas.py           # Pydantic request and response schemas
├── config.py            # Environment settings via pydantic-settings
├── requirements.txt     # Pinned project dependencies
├── .env.example         # Sample environment variables
└── tests/
    └── test_app.py      # Endpoint and database integration tests
```

## Local Setup

1. **Clone the repository and create a virtual environment:**
   ```bash
   git clone <your-repo-url>
   cd url_shortener
   python3 -m venv .venv
   source .venv/bin/activate
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure environment variables:**
   ```bash
   cp .env.example .env
   ```
   Default `.env` value:
   ```env
   DATABASE_URL=sqlite:///./shortener.db
   ```

4. **Start the development server:**
   ```bash
   fastapi dev main.py
   ```
   Interactive Swagger documentation is available at `http://127.0.0.1:8000/docs`.

5. **Run the test suite:**
   ```bash
   pytest
   ```

## API Reference

| Method | Endpoint | Description | Status Codes |
| :--- | :--- | :--- | :--- |
| `POST` | `/links` | Create a short URL (returns existing link if URL already exists) | `201`, `200`, `422` |
| `GET` | `/{short_code}` | Redirect to the original URL and increment click count | `302`, `404` |
| `GET` | `/links` | List all shortened URLs and their click counts | `200` |
| `GET` | `/links/{short_code}` | Get click statistics for a specific short code | `200`, `404` |
| `DELETE` | `/links/{short_code}` | Delete a shortened URL | `204`, `404` |

### Example Request (`POST /links`)

**Request Body:**
```json
{
  "url": "[https://www.google.com](https://www.google.com)"
}
```

**Response (`201 Created`):**
```json
{
  "short_url": "[http://127.0.0.1:8000/aB3x9Z_q](http://127.0.0.1:8000/aB3x9Z_q)"
}
```
