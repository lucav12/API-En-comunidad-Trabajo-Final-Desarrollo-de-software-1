from fastapi import FastAPI
from Routes.users_routes import router as users_router
from Routes.solicitud_routes import router as solicitud_router
from Routes.posts_routes import router as posts_router
from Routes.estadisticas_routes import router as estadisticas_router

app = FastAPI(title="MC - Mi Comunidad")

app.include_router(users_router, prefix="/usuarios", tags=["usuarios"])
app.include_router(solicitud_router, prefix="/solicitudes", tags=["solicitudes"])
app.include_router(posts_router, prefix="/posts", tags=["posts"])
app.include_router(estadisticas_router, prefix="/estadisticas", tags=["estadísticas"])

@app.get("/health")
def health():
    return {"status": "ok"}

