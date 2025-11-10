from fastapi import APIRouter, Request, status
from Services.posts_service import PostsService

router = APIRouter()
_service = PostsService()

@router.post("", status_code=status.HTTP_201_CREATED)
async def crear_post(request: Request):
    data = await request.json()
    return _service.crear_post(data)

@router.get("")
def listar_posts_usuario(usuario: int):
    return _service.listar_posts_usuario(usuario)

@router.get("/{id}")
def obtener_post(id: int):
    return _service.obtener_post(id)

@router.post("/{id}/like")
def dar_like(id: int, usuario: int):
    return _service.dar_like(id, usuario)

@router.get("/{id}/likes")
def obtener_likes(id: int):
    return _service.obtener_likes(id)

@router.post("/{id}/comentarios")
async def comentar(id: int, request: Request):
    data = await request.json()
    return _service.comentar(id, data)

@router.get("/{id}/comentarios")
def obtener_comentarios(id: int):
    return _service.obtener_comentarios(id)

# Estadísticas
@router.get("/estadisticas/mas-likeado")
def post_mas_likeado(fecha: str):
    return _service.post_mas_likeado(fecha)

@router.get("/estadisticas/mas-comentado")
def post_mas_comentado(fecha: str):
    return _service.post_mas_comentado(fecha)
