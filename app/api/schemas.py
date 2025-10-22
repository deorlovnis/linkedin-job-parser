from pydantic import BaseModel, HttpUrl
from typing import Optional, Union

# Pydantic is used here for data validation and serialization.
# It automatically validates incoming JSON requests against these models,
# converts them to Python objects, and handles JSON serialization of responses.
# This ensures type safety and proper data formatting throughout the API.


class JobParseRequest(BaseModel):
    """
    Schema for the incoming request to parse a job.
    """
    url: HttpUrl 

class Job(BaseModel):
    job_title: str
    job_linkedin_url: str 
    job_description: str
    company_name: str
    location: str
    seniority: Optional[str] = None
    employment_type: Optional[str] = None

class TaskResponse(BaseModel):
    """
    Schema for the response after a task has been successfully queued.
    """
    task_id: str
    status: str
    message: str

class TaskStatusResponse(BaseModel):
    """
    Schema for the response when checking the status of a task.
    """
    task_id: str
    status: str
    result: Optional[Union[Job, dict]] = None