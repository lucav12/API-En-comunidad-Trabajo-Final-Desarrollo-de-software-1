from repositories.repositories import posts_repo, users_repo
from entities.post import Post
from fastapi import HTTPException
from datetime import datetime

_repo = posts_repo
_repo_users = users_repo

class PostsService:
    MAX_POSTS_POR_DIA = 5

    def crear_post(self, data):
        id_usuario = int(data.get("id_usuario"))
        usuario = _repo_users.obtener(id_usuario)
        if not usuario:
            raise HTTPException(status_code=404, detail="Usuario no encontrado")

        # limitar posts diarios
        hoy = datetime.now().date()
        posts_usuario = [p for p in _repo.listar_por_usuario(id_usuario) if p.fecha_creacion.date() == hoy]
        if len(posts_usuario) >= self.MAX_POSTS_POR_DIA:
            raise HTTPException(status_code=400, detail="Máximo de posts diarios alcanzado")

        titulo = data.get("titulo", "").strip()
        cuerpo = data.get("cuerpo", "").strip()
        if not titulo or not cuerpo:
            raise HTTPException(status_code=400, detail="El título y cuerpo son obligatorios")

        post = Post(_repo.next_id(), id_usuario, titulo, cuerpo)
        return _repo.guardar(post)

    def obtener_post(self, id_post: int):
        post = _repo.obtener(id_post)
        if not post:
            raise HTTPException(status_code=404, detail="Post no encontrado")
        return post

    def listar_posts_usuario(self, id_usuario: int):
        return _repo.listar_por_usuario(id_usuario)

    # Likes
    def dar_like(self, id_post: int, id_usuario: int):
        post = self.obtener_post(id_post)
        if id_usuario in post.likes:
            raise HTTPException(status_code=400, detail="Ya diste like a este post")
        post.likes.append(id_usuario)
        return _repo.guardar(post)

    def obtener_likes(self, id_post: int):
        post = self.obtener_post(id_post)
        return {"total_likes": len(post.likes), "usuarios": post.likes}

    # Comentarios
    def comentar(self, id_post: int, data):
        post = self.obtener_post(id_post)
        id_usuario = data.get("id_usuario")
        texto = data.get("texto", "").strip()
        if not texto or len(texto) > 1000:
            raise HTTPException(status_code=400, detail="Comentario inválido o demasiado largo")
        comentario = {
            "id_usuario": id_usuario,
            "texto": texto,
            "fecha": datetime.now()
        }
        post.comentarios.append(comentario)
        return _repo.guardar(post)

    def obtener_comentarios(self, id_post: int):
        post = self.obtener_post(id_post)
        return post.comentarios

    # Estadísticas
    def post_mas_likeado(self, fecha: str):
        fecha_obj = datetime.strptime(fecha, "%Y-%m-%d").date()
        posts_dia = [p for p in _repo.listar_todos() if p.fecha_creacion.date() == fecha_obj]
        if not posts_dia:
            return None
        return max(posts_dia, key=lambda p: len(p.likes))

    def post_mas_comentado(self, fecha: str):
        fecha_obj = datetime.strptime(fecha, "%Y-%m-%d").date()
        posts_dia = [p for p in _repo.listar_todos() if p.fecha_creacion.date() == fecha_obj]
        if not posts_dia:
            return None
        return max(posts_dia, key=lambda p: len(p.comentarios))
    
        # ---------------------------------------------------------
    # Estadísticas generales
    # ---------------------------------------------------------
    def usuario_mas_activo(self, fecha: str):
        """
        Devuelve el usuario que más posteó en una fecha dada.
        """
        fecha_obj = datetime.strptime(fecha, "%Y-%m-%d").date()
        posts_dia = [p for p in _repo.listar_todos() if p.fecha_creacion.date() == fecha_obj]
        if not posts_dia:
            return None

        conteo = {}
        for p in posts_dia:
            conteo[p.id_usuario] = conteo.get(p.id_usuario, 0) + 1

        id_mas_activo = max(conteo, key=conteo.get)
        usuario = _repo_users.obtener(id_mas_activo)
        return {
            "usuario_id": id_mas_activo,
            "nombre_usuario": usuario.nombre if usuario else "Desconocido",
            "cantidad_posts": conteo[id_mas_activo]
        }

    def estadisticas_fecha(self, fecha: str):
        """
        Devuelve datos globales de una fecha: cantidad total de posts,
        promedio de likes y comentarios.
        """
        fecha_obj = datetime.strptime(fecha, "%Y-%m-%d").date()
        posts_dia = [p for p in _repo.listar_todos() if p.fecha_creacion.date() == fecha_obj]
        if not posts_dia:
            return {"mensaje": "No hubo posts en esa fecha"}

        total_posts = len(posts_dia)
        total_likes = sum(len(p.likes) for p in posts_dia)
        total_comentarios = sum(len(p.comentarios) for p in posts_dia)

        return {
            "fecha": fecha,
            "total_posts": total_posts,
            "promedio_likes": round(total_likes / total_posts, 2),
            "promedio_comentarios": round(total_comentarios / total_posts, 2)
        }

