from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from app.routers import auth
from app.services import Conflict, NotFound

app = FastAPI(title="Private Notes API")

@app.exception_handler(NotFound)
async def not_found_handler(request: Request, exc: NotFound):
    return JSONResponse(status_code=404, content={"detail": str(exc)})

@app.exception_handler(Conflict)
async def conflict_handler(request: Request, exc: Conflict):
    return JSONResponse(status_code=409, content={"detail": str(exc)})

app.include_router(auth.router)