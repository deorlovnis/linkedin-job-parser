import uuid
from typing import Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from fastapi import Depends
from datetime import datetime, UTC

from app.database import get_session
from app.models.jobtask import JobTask
from app.api.schemas import Job
from app.exceptions import TaskNotFoundError, InvalidTaskStateError

class JobTaskRepository:
    """Handles all database operations for JobTasks."""
    
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create_task(self, url: str) -> JobTask:
        """Creates a new task in the DB with PENDING status."""
        print(f"Creating task for URL: {url}")
        task = JobTask(url=url, status="PENDING")
        self.session.add(task)
        await self.session.commit()
        await self.session.refresh(task)
        return task

    async def get_task(self, task_id: uuid.UUID) -> Optional[JobTask]:
        """Fetches a single task by its UUID."""
        result = await self.session.execute(select(JobTask).where(JobTask.id == task_id))
        return result.scalars().first()

    async def set_task_success(self, task_id: uuid.UUID, result: Job):
        """Updates a task to SUCCESS and stores the result."""
        task = await self.get_task(task_id)
        if not task:
            raise TaskNotFoundError(task_id=str(task_id))

        if task.status != "PENDING":
            raise InvalidTaskStateError(
                task_id=str(task_id),
                current_state=task.status,
                expected_state="PENDING",
            )

        task.status = "SUCCESS"
        task.result = result.model_dump()
        task.error = None
        task.updated_at = datetime.now(UTC)
        self.session.add(task)
        await self.session.commit()

    async def set_task_failure(self, task_id: uuid.UUID, error_message: str):
        """Updates a task to FAILURE and stores the error."""
        task = await self.get_task(task_id)
        if not task:
            raise TaskNotFoundError(task_id=str(task_id))

        if task.status != "PENDING":
            raise InvalidTaskStateError(
                task_id=str(task_id),
                current_state=task.status,
                expected_state="PENDING",
            )

        task.status = "FAILURE"
        task.error = error_message
        task.result = None
        task.updated_at = datetime.now(UTC)
        self.session.add(task)
        await self.session.commit()

async def get_repository(session: AsyncSession = Depends(get_session)) -> JobTaskRepository:
    return JobTaskRepository(session=session)