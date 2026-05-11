from fastapi import FastAPI

app=FastAPI()

@app.get("/")

def hume():
	return{"message:AI job portal working"}
