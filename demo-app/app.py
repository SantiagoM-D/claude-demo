from fastapi import FastAPI
from routes.users import router as users_router
from routes.calc import router as calc_router

app = FastAPI(
    title="Claude Code Demo API",
    description="FastAPI app con bugs intencionales para practicar con Claude Code",
    version="1.0.0",
)

app.include_router(users_router)
app.include_router(calc_router)


@app.get("/")
def root():
    return {"message": "Claude Code Demo API", "docs": "/docs"}
