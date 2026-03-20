from fastapi import FastAPI, HTTPException

app = FastAPI()

@app.get("/")
def health_check():
	raise HTTPException(
		status_code=200,
		detail="ok"
	)
