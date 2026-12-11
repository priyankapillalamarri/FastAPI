from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def get_product():
    return {"message": "hi bro wassup"}

@app.get("/product")
def get_product():
    return {"prodid":101,
            "prod_name":"prod",
            "prod_cost": 3000}

@app.get("/user")
def get_product():
    return {"user":1,
            "user_name":"priya",
            "user_place":"hyd"}