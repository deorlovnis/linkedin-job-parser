.PHONY: install setup run

install:
	@if [ ! -d "linkedin-job-parser" ]; then \
		echo "Creating virtual environment..."; \
		python3 -m venv linkedin-job-parser; \
	fi
	@echo "Installing dependencies..."
	./linkedin-job-parser/bin/pip install -r requirements.txt

setup:
	./linkedin-job-parser/bin/python -c "import asyncio; from app.database import create_db_and_tables; from app.models import job, jobtask; asyncio.run(create_db_and_tables())"

run:
	./linkedin-job-parser/bin/uvicorn app.main:app
