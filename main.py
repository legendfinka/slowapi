from fastapi import FastAPI

app = FastAPI()


@app.get('/')
def index():
    return {'data': {'name': 'Julio'}}


@app.get('/about')
def about():
    return 'abss'
