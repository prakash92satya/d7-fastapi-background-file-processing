from fastapi import APIRouter, UploadFile, File, BackgroundTasks
from app.services.file_service import save_file
from app.services.email_service import send_task_email
from app.services.cache_service import get_tasks_cache, set_tasks_cache

router = APIRouter()

# In-memory DB (for demo)
tasks_db = []

@router.post("/tasks/")
async def create_task(
    name: str,
    file: UploadFile = File(...),
    background_tasks: BackgroundTasks = None
):
    file_path = save_file(file)

    task = {
        "id": len(tasks_db) + 1,
        "name": name,
        "file": file_path
    }

    tasks_db.append(task)

    # Invalidate cache
    set_tasks_cache(tasks_db)

    # Background email
    background_tasks.add_task(send_task_email, name)

    return {"message": "Task created", "task": task}


@router.get("/tasks/")
def get_tasks():
    cached = get_tasks_cache()
    
    if cached:
        return {"source": "cache", "data": cached}
    
    set_tasks_cache(tasks_db)
    return {"source": "db", "data": tasks_db}