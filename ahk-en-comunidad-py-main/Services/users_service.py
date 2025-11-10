from repositories.repositories import users_repo,solicitud_repo
from entities.user import Usuario
from fastapi import HTTPException
from datetime import datetime

_repo = users_repo
_repoSolicitud = solicitud_repo

class UsersService:

    def crear_usuario(self, data):

        # Verificar si el email ya existe
        email = data.get("email", "").lower()
        if self.existe_email(email):
            raise HTTPException(status_code=409, detail="El email ya existe")
    
        biografia = data.get("biografia").strip()
        if len(biografia) > 500:
            raise HTTPException(status_code=400, detail="La biografía no puede tener más de 500 caracteres")

        # Crear instancia de Usuario
        usuario = Usuario(
            id=_repo.next_id(),
            nombre=data.get("nombre", "").strip(),
            apellido=data.get("apellido", "").strip(),
            email=email,
            fecha_nacimiento=str(data.get("fecha_nacimiento", "")),
            biografia=biografia,
            provincia=data.get("provincia", "").strip(),
            localidad=data.get("localidad", "").strip(),
            gustos_musicales=data.get("gustos_musicales", []) or []
        )

        # Guardar en el repositorio
        usuario_guardado = _repo.guardar(usuario)

        return usuario_guardado
    

    def existe_email(self, email: str) -> bool:
        return _repo.obtener_por_email(email) is not None


    def listar_usuarios(self):
        return _repo.listar_usuarios()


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


    def agregar_gustos(self, id, data):
        usuario = self.obtener_usuario(id)

        gustos = data.get("gustos_musicales")
        gustos_normalizados = [str(gusto).strip().lower() for gusto in gustos]

        usuario.agregar_gustos(gustos_normalizados)
        
        return _repo.actualizar(usuario)
    
    def cant_usuarios_comparten_gustos(self, gusto_musical: str):
        usuarios = self.listar_usuarios()

        gusto_normalizado = gusto_musical.strip().lower()


        usuarios_con_gustos_iguales = [
            usuario for usuario in usuarios 
            if gusto_normalizado in usuario.gustos_musicales
        ]
        
        return len(usuarios_con_gustos_iguales)

    def listar_gustos(self, id):
        usuario = self.obtener_usuario(id)
        
        return usuario.gustos_musicales
    
    def contar_usuarios_por_provincia(self, provincia: str):
        usuarios = self.listar_usuarios()
        provincia_normalizada = provincia.strip().lower()

        conteo = len([
            usuario for usuario in usuarios
            if usuario.provincia.strip().lower() == provincia_normalizada
        ])

        return conteo
    
    def contar_usuarios_por_localidad(self, localidad: str):
        usuarios = self.listar_usuarios()
        localidad_normalizada = localidad.strip().lower()

        conteo = len([
            usuario for usuario in usuarios
            if usuario.localidad.strip().lower() == localidad_normalizada
        ])
        
        return conteo
    
    def contar_usuarios_mayores_de(self, edad: int):
        usuarios = self.listar_usuarios()
        hoy = datetime.now()

        def calcular_edad(fecha_nacimiento_str):
            try:
                fecha_nac = datetime.strptime(fecha_nacimiento_str, "%Y-%m-%d")
                edad_calculada = hoy.year - fecha_nac.year - ((hoy.month, hoy.day) < (fecha_nac.month, fecha_nac.day))
                return edad_calculada
            except ValueError:
                return -1 # Retorna un valor que no cumple la condición si la fecha es inválida

        conteo = len([
            usuario for usuario in usuarios
            if calcular_edad(usuario.fecha_nacimiento) >= edad
        ])
        
        return conteo
    def obtener_amigos(self, id_usuario: int):
        solicitudes_aceptadas = _repoSolicitud.obtener_solicitudes_aceptadas(id_usuario)


        nombres_amigos = []
        for solicitud in solicitudes_aceptadas:
            if solicitud.id_receptor != id_usuario:
                nombre = _repo.obtener_nombre_por_id(solicitud.id_receptor)
                nombres_amigos.append(nombre)

            if solicitud.id_emisor != id_usuario:
                nombre = _repo.obtener_nombre_por_id(solicitud.id_emisor)
                nombres_amigos.append(nombre)

        return nombres_amigos

    def obtener_solicitudes_pendientes_enviadas(self, id_usuario: int):
        solicitudes_pendientes = _repoSolicitud.obtener_solicitudes_pendientes_enviadas(id_usuario)

        return solicitudes_pendientes


    def obtener_solicitudes_pendientes_recibidas(self, id_usuario: int):
        solicitudes_pendientes = _repoSolicitud.obtener_solicitudes_pendientes_recibidas(id_usuario)

        return solicitudes_pendientes

    def obtener_solicitudes_enviadas_rechazadas(self, id_usuario: int):
        solicitudes_rechazadas = _repoSolicitud.obtener_solicitudes_enviadas_rechazadas(id_usuario)

        return solicitudes_rechazadas

  #estadisticas de solicitudes de usuarios

    def usuario_es_spammer(self, id_usuario: int):
        cantidad_solicitudes_enviadas = len(_repoSolicitud.obtener_solicitudes_pendientes_enviadas(id_usuario))

        if cantidad_solicitudes_enviadas > 2: 
            return ("El usuario es spammer")
    
    def usuario_es_callado(self, id_usuario: int):
        cantidad_de_amigos = len(_repoSolicitud.obtener_amigos(id_usuario))

        if cantidad_de_amigos < 2: 
            return ("El usuario es callado")

    def usuario_mas_rechazado(self, idusuario: int):
        cantidad_solicitudes_rechazadas = len(_repoSolicitud.obtener_solicitudes_enviadas_rechazadas(id_usuario))

        if cantidad_solicitudes_rechazadas > 2: 
            return ("El usuario es el mas rechazado")

