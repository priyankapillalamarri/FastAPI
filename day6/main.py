from fastapi import FastAPI, Request
from schema import CreateUserSchema
from exceptions import ValidPasswordError
from fastapi.responses import JSONResponse

app = FastAPI()

@app.exception_handler(ValidPasswordError)
async def ValidPasswor_Exception_Handler(request: Request, exec : ValidPasswordError):
    return JSONResponse(
        status_code = 400,
        content = {"message":f"{exec.message}"}
    )

@app.post('/user')
def create_user(user: CreateUserSchema):
    return user