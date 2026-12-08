# Job Feed Starter

A small Python job feed developed as part of the Beep Engineering hiring task. The application processes 325 fictional job posts, removes duplicates, normalizes city names and provides a searchable job feed through a REST API.

## Live Development

The application is deployed on Vercel.

- **Base URL:** https://beep-job-feed-api-gamma.vercel.app/
- **Search API:** https://beep-job-feed-api-gamma.vercel.app/jobs
- **Example Search:** https://beep-job-feed-api-gamma.vercel.app/jobs?city=Pune&q=analyst
- **Swagger Documentation:** https://beep-job-feed-api-gamma.vercel.app/docs

## Tech Stack

- Python 3.15.2 (Local Development)
- Python 3.14 (Vercel Development)
- FastAPI
- Uvicorn
- Pytest
- JSON

## Changes Implemented

- Fixed case-sensitive city alias lookup.
- Corrected minimum experience calculation.
- Fixed case-sensitive duplicate detection.
- Added job search with city, role and fresher eligibility filters.
- Added a REST API with newest-first sorting.

## Project Setup

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment on Windows:

```bash
venv\Scripts\activate.bat
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Run the Application

```bash
python -m uvicorn main:app --reload
```

Base URL: `http://127.0.0.1:8000`

## API Endpoint

`GET /jobs`

| Parameter    | Type      | Default    | Description                   |

| city         | string    | None       | Filter by city                |
| q            | string    | None       | Search by job title           |
| fresher_only | boolean   | true       | Filter fresher-eligible jobs  |

### Example Requests

```http
GET /jobs
GET /jobs?city=Pune
GET /jobs?q=analyst
GET /jobs?city=Pune&q=analyst
GET /jobs?fresher_only=false
```

The API returns a JSON array of matching jobs sorted by posting date in descending order. City and role filters are case-insensitive.

## Run Tests

```bash
python -m pytest -q
```

Test result:

```text
3 passed```

All original test cases pass without modifying the supplied tests.

## Development Notes
Refer to `NOTES.md` for bug fixes, implementation changes and known limitations. Refer to `ISSUE.md` for the original assignment requirements.

## Live Deployment

The application is deployed on Vercel.