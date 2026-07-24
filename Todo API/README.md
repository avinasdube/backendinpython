# TODO API

A Todo REST API that supports complete CRUD operations with in-memory storage.

## High Level Architecture
```
Create Todo

↓

Read Todos

↓

Update Todo

↓

Delete Todo
```

## Low Level Architecture

```
Frontend

↓

POST /todos

↓

FastAPI

↓

Python Function

↓

Return JSON

↓

Frontend
```
