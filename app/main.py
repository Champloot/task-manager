from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.responses import Response

app = FastAPI()

TASKS = {}

class TaskBase(BaseModel):
	title: str
	description: str | None = None
	# completed: bool

class TaskUpdate(TaskBase):
	title: str
	description: str | None = None
	# completed: bool | None = None

@app.get("/health")
def health_check():
	return Response(status_code=200)

@app.get("/task")
def get_task(title: str | None = None):
	if title is None:
		return {"all tasks": list(f"{t}: {TASKS[t]}" for t in TASKS)}

	if title not in TASKS:
		raise HTTPException(
			status_code=404,
			detail=f"Task '{title}' not found",
		)

	return {"task": title, "description": TASKS[title]}

@app.post("/task/{title}")
def create_task(title: str, description: str = ""):
	if title in TASKS:
		raise HTTPException(
			status_code=400,
			detail=f"Task '{title}' already exists",
		)

	TASKS[title] = description

	return {
		"message": f"Task '{title}' created",
		"title": title,
		"description": description,
	}

@app.post("/change/status")
def desc_change(task: TaskUpdate):
	if task.title not in TASKS:
		raise HTTPException(
			status_code=404,
			detail=f"Task '{task.title}' not found",
		)

	TASKS[task.title] = task.description

	return {
		"message": "Description changed",
		"task": task.title,
		"description": task.description,
	}