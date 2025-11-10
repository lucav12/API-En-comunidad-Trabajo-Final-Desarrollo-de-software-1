from datetime import datetime
from typing import List

class Post:
    def __init__(self, id_post: int, id_usuario: int, titulo: str, cuerpo: str, fecha_creacion: datetime = None):
        if len(cuerpo) > 3000:
            raise ValueError("El cuerpo del post no puede superar los 3000 caracteres")
        self.id = id_post
        self.id_usuario = id_usuario
        self.titulo = titulo.strip()
        self.cuerpo = cuerpo.strip()
        self.fecha_creacion = fecha_creacion or datetime.now()
        self.likes: List[int] = []
        self.comentarios: List[dict] = []