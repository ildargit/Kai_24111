from fastapi import APIRouter, HTTPException, status
from sqlalchemy import select

from ..deps import CurrentUser, DBSession
from ..models import Task
from ..schemas import TaskCreate, TaskResponse, TaskUpdate

router = APIRouter(prefix="/tasks", tags=["tasks"])


async def _get_owned_task(task_id: int, user, db) -> Task:
    result = await db.execute(
        select(Task).where(Task.id == task_id, Task.owner_id == user.id)
    )
    task = result.scalar_one_or_none()
    if task is None:
        # Специально 404, а не 403 — чтобы не раскрывать,
        # существует ли чужая задача.
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with id {task_id} was not found",
        )
    return task


@router.post("", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
async def create_task(task: TaskCreate, db: DBSession, current_user: CurrentUser):
    db_task = Task(
        title=task.title,
        description=task.description,
        is_completed=False,
        owner_id=current_user.id,
    )
    db.add(db_task)
    await db.commit()
    await db.refresh(db_task)
    return db_task


@router.get("", response_model=list[TaskResponse])
async def list_tasks(db: DBSession, current_user: CurrentUser):
    result = await db.execute(select(Task).where(Task.owner_id == current_user.id))
    return result.scalars().all()


@router.get("/{task_id}", response_model=TaskResponse)
async def get_task(task_id: int, db: DBSession, current_user: CurrentUser):
    return await _get_owned_task(task_id, current_user, db)


@router.patch("/{task_id}", response_model=TaskResponse)
async def update_task(
    task_id: int,
    task_in: TaskUpdate,
    db: DBSession,
    current_user: CurrentUser,
):
    task = await _get_owned_task(task_id, current_user, db)

    for field, value in task_in.model_dump(exclude_unset=True).items():
        setattr(task, field, value)

    await db.commit()
    await db.refresh(task)
    return task


@router.put("/{task_id}", response_model=TaskResponse)
async def complete_task(task_id: int, db: DBSession, current_user: CurrentUser):
    task = await _get_owned_task(task_id, current_user, db)
    task.is_completed = True
    await db.commit()
    await db.refresh(task)
    return task


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_task(task_id: int, db: DBSession, current_user: CurrentUser):
    task = await _get_owned_task(task_id, current_user, db)
    await db.delete(task)
    await db.commit()
