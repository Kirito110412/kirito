from fastapi import APIRouter
from pydantic import BaseModel
import psutil

router = APIRouter()

class SystemStatus(BaseModel):
    cpu_percent: float
    memory_percent: float
    status: str

@router.get("/status", response_model=SystemStatus)
def get_system_status():
    """Returns basic system status."""
    return SystemStatus(
        cpu_percent=psutil.cpu_percent(),
        memory_percent=psutil.virtual_memory().percent,
        status="Online"
    )
