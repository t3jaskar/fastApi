from fastapi import FastAPI

app = FastAPI()

@app.get('/')

def index():
    
    return {"developer":{"name":"tejas"}}


@app.get("/about")

def aboout():
    
    return "hello this is about page"