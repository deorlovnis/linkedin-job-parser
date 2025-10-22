import logging
import uuid
import asyncio
from app.database import AsyncSessionLocal
from app.services.job_task_repository import JobTaskRepository
from app.services.parsing_service import parsing_service, ParsingException

logger = logging.getLogger(__name__)


async def run_parsing_task(task_id: uuid.UUID, url: str):
    """
    The background task function, adapted for FastAPI's BackgroundTasks.

    This async function runs the synchronous, blocking scraping code in a separate
    thread to prevent it from blocking the server's event loop. It creates
    its own async DB session to update the task status.
    """
    logger.info(f"Background task {task_id} starting for URL: {url}")

    async with AsyncSessionLocal() as session:
        repo = JobTaskRepository(session)
        try:
            job_result = await asyncio.to_thread(
                parsing_service.parse_job_from_url, url
            )

            await repo.set_task_success(task_id, job_result)
            logger.info(f"Task {task_id} completed successfully.")

        except (ParsingException, Exception) as e:
            logger.error(f"Task {task_id} failed: {e}")
            await repo.set_task_failure(task_id, str(e))