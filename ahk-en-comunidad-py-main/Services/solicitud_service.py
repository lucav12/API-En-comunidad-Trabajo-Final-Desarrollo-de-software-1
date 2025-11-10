from repositories.repositorys import users_repo,solicitud_repo
from entities.solicitud import Solicitud
from fastapi import HTTPException
from datetime import datetime

_repo = solicitud_repo
_repoUsers = users_repo

class SolicitudService:
    

    def crear_solicitud(self, data):
        # Comprobar que existe el id_emisor 
        id_emisor = data.get("id_emisor", "")
        if self.existe_id(id_emisor) == None:
            raise HTTPException(status_code=409, detail="El id no es valido emisor")

        # Comprobar que existe el id_receptor
        id_receptor = data.get("id_receptor", "")
        if self.existe_id(id_receptor) == None:
            raise HTTPException(status_code=409, detail="El id no es valido receptor")
            
        # Comprobar los id no sean iguales
        if self.es_mismo_id(id_emisor, id_receptor):
            print("id emisor:",id_emisor)
            print("id emisor:",id_receptor)
            raise HTTPException(status_code=409, detail="No se puede enviar una solicitud a uno mismo")



        solicitud = Solicitud(
            id_solicitud=_repo.next_id(),
            id_emisor=int(id_emisor),
            nombre_emisor=_repoUsers.obtener_nombre_por_id(int(id_emisor)),
            id_receptor=id_receptor,
            nombre_receptor=_repoUsers.obtener_nombre_por_id(int(id_receptor))
        )

        # Guardar en el repositorio
        solicitud_guardado = _repo.guardar(solicitud)

        return solicitud_guardado

    def modificar_solicitud(self,data, id):
        estado = data.get("estado", "")

        solicitud = _repo.obtener(id)

        solicitud_modif = _repo.modificarEstado(estado,solicitud)

        return solicitud_modif



    def existe_id(self, id: int) -> bool:
        return _repo.obtener(id) is not None
    
    def es_mismo_id(self, id_emisor: int, id_receptor: int) -> bool:
        return id_emisor == id_receptor


    def listar_solicitudes(self):
        return _repo.listar_solicitudes()


    def obtener_usuario(self, id):
        usuario = _repo.obtener(id)
    
        if not usuario:
            raise HTTPException(status_code=404, detail="Usuario no encontrado")
            
        return usuario

    def actualizar_usuario(self, id, data):

        usuario = self.obtener_usuario(id)

        biografia = data.get("biografia").strip()
        if len(biografia) > 500:
            raise HTTPException(status_code=400, detail="La biografía no puede tener más de 500 caracteres")
            
        usuario.biografia = biografia if biografia else usuario.biografia
        usuario.email = data.get("email").strip().lower() if data.get("email") else usuario.email
        usuario.fecha_nacimiento = data.get("fecha_nacimiento").strip() if data.get("fecha_nacimiento") else usuario.fecha_nacimiento
        usuario.provincia = data.get("provincia").strip() if data.get("provincia") else usuario.provincia
        usuario.localidad = data.get("localidad").strip() if data.get("localidad") else usuario.localidad
        usuario.gustos_musicales = data.get("gustos_musicales") if data.get("gustos_musicales") else usuario.gustos_musicales
        usuario.nombre = data.get("nombre").strip() if data.get("nombre") else usuario.nombre
        usuario.apellido = data.get("apellido").strip() if data.get("apellido") else usuario.apellido

        return _repo.actualizar(usuario)

    
        
        
     
