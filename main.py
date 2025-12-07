from fastapi import FastAPI
from Routes.users_routes import router as users_router
from Routes.solicitud_routes import router as solicitud_router
from Routes.post_routes import router as posts_router
from Routes.stats_routes import router as stats_router

app = FastAPI(title="EC - En Comunidad")

app.include_router(users_router, prefix="/usuarios", tags=["usuarios"])
app.include_router(solicitud_router, prefix="/solicitudes", tags=["solicitudes"])
app.include_router(stats_router, prefix="/stats", tags=["stats"])
app.include_router(posts_router, prefix="/posts", tags=["posts"])

@app.get("/")
async def root():
    return {"message":"Welcome to the API"}

