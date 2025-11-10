from fastapi import APIRouter, status, Request
from Services.solicitud_service import SolicitudService

_service = SolicitudService()

router = APIRouter()

@router.get("")
async def listar_solicitudes():
    return _service.listar_solicitudes()

@router.post("/solicitud-amistad", status_code=status.HTTP_200_OK)
async def crear_usuario(request: Request):
    data = await request.json()


    return _service.crear_solicitud(data)

@router.put("/solicitud-amistad/{id}", status_code=status.HTTP_200_OK)
async def modificar_solicitud(id : int, request: Request):
    data = await request.json()

    return _service.modificar_solicitud(data,id)
