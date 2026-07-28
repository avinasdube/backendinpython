from fastapi import FastAPI
from app.routers.todos import router as todos_router

app = FastAPI()

app.include_router(todos_router)

# default route
@app.get("/")
def home():
    return {
        "message": "Todo API is running!"
    }

# route for about project
@app.get("/about")
def about():
    return {
        "project": "Todo API",
        "version": "1.0"
    }
