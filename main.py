from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def hello_world():
    return {
        "message" : "Hello World"
    }

@app.get("/")
def health_check():
    return {
        "message":"Health check is done!"
    }

@app.get("/users")
def get_userd():
    return {
        "users": [
            {
                "id": 1,
                "name":"Dipmala Inkar",
                "occupation":"Engineer"
            }
        ]
    }