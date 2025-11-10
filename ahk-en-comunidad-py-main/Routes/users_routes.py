from fastapi import APIRouter, status, Request
from Services.users_service import UsersService

_service = UsersService()

router = APIRouter()

@router.get("")
async def listar_usuarios():
    return _service.listar_usuarios()

@router.post("", status_code=status.HTTP_200_OK)
async def crear_usuario(request: Request):
    data = await request.json()

    return _service.crear_usuario(data)

@router.get("/{id}")
def obtener_usuario(id):
    return _service.obtener_usuario(int(id))

@router.put("/{id}")
async def actualizar_usuario(id, request: Request):
    data = await request.json()

    return _service.actualizar_usuario(int(id), data)
    

@router.get("/{id}/gustos-musicales")
def listar_gustos(id):
    return _service.listar_gustos(int(id))

@router.post("/{id}/gustos-musicales")
async def agregar_gustos(id, request: Request):
    data = await request.json()

    return _service.agregar_gustos(int(id), data)
    
@router.get("/por-gusto/{gusto}")
async def contar_por_gustos_iguales_por_usuarios(gusto: str):
    conteo = _service.cant_usuarios_comparten_gustos(gusto)
    return {"cantidad de usuarios que comparten este gusto:": conteo}

@router.get("/por-provincia")
def contar_por_provincia(provincia: str):
    conteo = _service.contar_usuarios_por_provincia(provincia)
    return {"provincia": provincia, "conteo": conteo}

@router.get("/por-localidad")
def contar_por_localidad(localidad: str):
    conteo = _service.contar_usuarios_por_localidad(localidad)
    return {"localidad": localidad, "conteo": conteo}

@router.get("/mayores-de")
def contar_mayores_de(edad: int):
    conteo = _service.contar_usuarios_mayores_de(edad)
    return {"edad": edad, "conteo": conteo}

@router.get("/usuarios/{id}/mostrar-amigos", status_code=status.HTTP_200_OK)
async def obtener_amigos(id: int):
    return _service.obtener_amigos(id)

@router.get("/usuarios/{id}/amigos-pendientes-recibidas", status_code=status.HTTP_200_OK)
async def obtener_solicitudes_pendientes_recibidas(id: int):
    return _service.obtener_solicitudes_pendientes_recibidas(id)

@router.get("/usuarios/{id}/amigos-pendientes-enviadas", status_code=status.HTTP_200_OK)
async def obtener_solicitudes_pendientes_enviadas(id: int):
    return _service.obtener_solicitudes_pendientes_enviadas(id)

@router.get("/usuarios/{id}/amigos-rechazadas", status_code=status.HTTP_200_OK)
async def obtener_solicitudes_enviadas_rechazadas(id: int):
    return _service.obtener_solicitudes_enviadas_rechazadas(id)

@router.get("/usuarios/consulta-spamer/{id}", status_code=status.HTTP_200_OK)
async def consultar_usuario_spamer(id: int):
    return _service.usuario_es_spammer(id)

@router.get("/usuarios/consulta-callado/{id}", status_code=status.HTTP_200_OK)
async def consultar_usuario_callado(id: int):
    return _service.usuario_es_callado(id)

@router.get("/usuarios/consulta-mas-rechazado/{id}", status_code=status.HTTP_200_OK)
async def consultar_usuario_mas_rechazado(id: int):
    return _service.usuario_mas_rechazado(id)