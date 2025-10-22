# LinkedIn Job Parser

FastAPI service that asynchronously scrapes LinkedIn job postings and extracts structured data.

## Quick Start

```bash
make install  # Creates venv + installs dependencies
make setup    # Creates database tables
make run      # Starts the server
```

## API

- `POST /api/job-parser/` - Submit a LinkedIn job URL for parsing
- `GET /api/job-parser/{task_id}` - Check parsing status and results

## Configuration

Copy `.env.example` to `.env` to customize settings:

```bash
cp .env.example .env
```

## Requirements

- Python 3.8+
- Firefox browser
- geckodriver (for Selenium)