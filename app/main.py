from fastapi import FastAPI

app = FastAPI(title="Student showcase app")

# See the /docs in the browser
@app.get("/")
def read_root():
    return {"message":"Hello from the student app"}

@app.get("/students/{username}")
def get_student(username: str):
    return { "username": username}

