from fastapi import FastAPI

app = FastAPI()

@app.get('/root')
def get_root():
    return {"msg": "ok , here we go!"}