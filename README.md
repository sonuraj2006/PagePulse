# 🚀 Page Pulse

A lightweight full-stack web application that analyzes a webpage and provides useful SEO and accessibility metrics.

---

## Features

- Analyze any public website
- HTTP Status Code
- Response Time
- Page Title
- Meta Description
- H1 Tag Count
- Images Missing Alt Text
- Approximate Word Count
- Responsive UI
- REST API using FastAPI

---

## Tech Stack

### Backend
- Python
- FastAPI
- Requests
- BeautifulSoup
- LXML

### Frontend
- HTML
- CSS
- JavaScript

### Testing
- Pytest

---

## Folder Structure

```
PagePulse/
│
├── backend/
├── frontend/
├── tests/
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Installation

```bash
git clone <repository>

cd PagePulse

python -m venv venv

venv\Scripts\activate

pip install -r requirements.txt

uvicorn backend.main:app --reload
```

---

## API Endpoint

POST

```
/analyze
```

Example

```json
{
    "url":"https://github.com"
}
```

---

## Example Response

```json
{
  "http_status":200,
  "response_time_seconds":1.5,
  "page_title":"GitHub",
  "meta_description":"...",
  "h1_count":4,
  "images_without_alt":17,
  "approximate_word_count":1203
}
```

---

## Running Tests

```bash
python -m pytest
```

---

## AI Usage

AI tools (ChatGPT) were used to assist with:
- Project planning
- Code refactoring
- UI improvements
- README drafting

All implementation, testing, debugging, and final verification were completed manually.

---

## Design Decisions

### 1. FastAPI for Backend

I chose FastAPI because it provides automatic request validation using Pydantic, is lightweight, and offers excellent performance for building REST APIs.

---

### 2. BeautifulSoup for HTML Parsing

BeautifulSoup was selected because it provides a simple and reliable way to extract HTML elements such as the page title, meta description, headings, and images while handling imperfect HTML gracefully.

---

### 3. Separate Backend and Frontend

The project is organized into separate backend and frontend folders to improve maintainability. This structure keeps API logic independent from the user interface, making future development and deployment easier.

---
## Live Demo

Frontend:
https://pagepulse-yvfp.onrender.com/

API:
https://pagepulse-yvfp.onrender.com/docs

## Repository

https://github.com/sonuraj2006/PagePulse

# 🚀 Page Pulse

![Python](https://img.shields.io/badge/Python-3.14-blue)

![FastAPI](https://img.shields.io/badge/FastAPI-Backend-green)

## Author

**Sonuraj**

Built as part of the Digital Heroes Software Development Internship Selection Task.
