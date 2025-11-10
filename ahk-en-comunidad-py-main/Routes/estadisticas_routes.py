from fastapi import APIRouter
from Services.estadisticas_service import EstadisticasService

router = APIRouter()
_service = EstadisticasService()

@router.get("/usuarios-mas-activos")
def usuarios_mas_activos(top: int = 5):
    return _service.usuarios_mas_activos(top)

@router.get("/usuarios-mas-likes")
def usuarios_con_mas_likes(top: int = 5):
    return _service.usuarios_con_mas_likes(top)

@router.get("/usuarios-mas-comentados")
def usuarios_con_mas_comentarios(top: int = 5):
    return _service.usuarios_con_mas_comentarios_recibidos(top)

@router.get("/resumen")
def resumen_global():
    return _service.resumen_global()
