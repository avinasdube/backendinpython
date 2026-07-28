import uuid
from fastapi import APIRouter, HTTPException, Response
from app.database import todos
from app.models import TodoCreate, TodoResponse, TodoUpdate

router = APIRouter()

# creating todos
@router.post("/todos", response_model=TodoResponse, status_code=201)
def create_todo(todo: TodoCreate):
    todo_item = {
        "id": str(uuid.uuid4()),
        "title": todo.title,
        "description": todo.description,
        "completed": False
    }

    todos.append(todo_item)
    return todo_item

# fetching todos
@router.get("/todos", response_model=list[TodoResponse])
def get_todos():
    return todos


# fetch id'd todo
@router.get("/todos/{todo_id}", response_model=TodoResponse)
def get_todo(todo_id: str):
    for todo in todos:
        if todo["id"] == todo_id:
            return todo

    raise HTTPException(
        status_code=404,
        detail="Todo not found"
    )

# update a specific todo
@router.patch("/todos/{todo_id}", response_model=TodoResponse)
def update_todo(todo_id: str, update: TodoUpdate):
    for todo in todos:
        if todo["id"] == todo_id:
            if update.title is not None:
                todo["title"] = update.title

            if update.description is not None:
                todo["description"] = update.description

            if update.completed is not None:
                todo["completed"] = update.completed

            return todo

    raise HTTPException(
        status_code=404,
        detail="Todo not found"
    )


# delete a todo
@router.delete("/todos/{todo_id}")
def delete_todo(todo_id: str):
    for index, todo in enumerate(todos):
        if todo["id"] == todo_id:
            todos.pop(index)
            return Response(status_code=204)

    raise HTTPException(
        status_code=404,
        detail="Todo not found"
    )
