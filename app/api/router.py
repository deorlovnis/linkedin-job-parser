import uuid
from fastapi import APIRouter, status, Depends, BackgroundTasks, HTTPException

from .schemas import JobParseRequest, TaskResponse, TaskStatusResponse
from app.services.job_task_repository import JobTaskRepository, get_repository
from app.worker.tasks import run_parsing_task


router = APIRouter(prefix="/job-parser", tags=["Job Parser"])


@router.post(
    '/',
    response_model=TaskResponse,
    status_code=status.HTTP_202_ACCEPTED,
    summary="Submit a LinkedIn job URL for parsing",
)
async def start_parsing_job(
    request: JobParseRequest,
    background_tasks: BackgroundTasks,
    repo: JobTaskRepository = Depends(get_repository),
):
    """
    Accepts a LinkedIn job URL, saves it to the DB,
    and queues it for background processing.
    """
    task = await repo.create_task(url=str(request.url))

    background_tasks.add_task(run_parsing_task, task_id=task.id, url=task.url)

    return {
        'task_id': str(task.id),
        'status': 'PENDING',
        'message': 'Job parsing task has been accepted and is pending execution.'
    }


@router.get(
    "/{task_id}",
    response_model=TaskStatusResponse,
    summary="Retrieve the status and result of a parsing task",
)
async def get_task_status(
    task_id: uuid.UUID, repo: JobTaskRepository = Depends(get_repository)
):
    """
    Fetches the status of a previously submitted parsing task from the database.
    """
    task = await repo.get_task(task_id)

    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    result_data = None
    if task.status == "SUCCESS":
        result_data = task.result
    elif task.status == "FAILURE":
        result_data = {"error": task.error}

    return {
        "task_id": str(task.id),
        "status": task.status,
        "result": result_data,
    }