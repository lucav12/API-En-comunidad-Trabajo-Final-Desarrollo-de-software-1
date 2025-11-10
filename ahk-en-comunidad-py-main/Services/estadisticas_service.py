from repositories.repositories import posts_repo, users_repo, solicitud_repo
from datetime import datetime

_repo_posts = posts_repo
_repo_users = users_repo
_repo_solicitudes = solicitud_repo

class EstadisticasService:

    def usuarios_mas_activos(self, top: int = 5):
        """
        Usuarios con más posts publicados.
        """
        conteo = {}
        for p in _repo_posts.listar_todos():
            conteo[p.id_usuario] = conteo.get(p.id_usuario, 0) + 1

        ranking = sorted(conteo.items(), key=lambda x: x[1], reverse=True)[:top]
        resultado = []
        for id_usuario, cantidad in ranking:
            usuario = _repo_users.obtener(id_usuario)
            resultado.append({
                "usuario_id": id_usuario,
                "nombre_usuario": usuario.nombre if usuario else "Desconocido",
                "cantidad_posts": cantidad
            })
        return resultado

    def usuarios_con_mas_likes(self, top: int = 5):
        """
        Usuarios que sus posts acumulan más likes en total.
        """
        conteo = {}
        for p in _repo_posts.listar_todos():
            conteo[p.id_usuario] = conteo.get(p.id_usuario, 0) + len(p.likes)

        ranking = sorted(conteo.items(), key=lambda x: x[1], reverse=True)[:top]
        resultado = []
        for id_usuario, likes in ranking:
            usuario = _repo_users.obtener(id_usuario)
            resultado.append({
                "usuario_id": id_usuario,
                "nombre_usuario": usuario.nombre if usuario else "Desconocido",
                "total_likes_recibidos": likes
            })
        return resultado

    def usuarios_con_mas_comentarios_recibidos(self, top: int = 5):
        """
        Usuarios que sus posts recibieron más comentarios.
        """
        conteo = {}
        for p in _repo_posts.listar_todos():
            conteo[p.id_usuario] = conteo.get(p.id_usuario, 0) + len(p.comentarios)

        ranking = sorted(conteo.items(), key=lambda x: x[1], reverse=True)[:top]
        resultado = []
        for id_usuario, comentarios in ranking:
            usuario = _repo_users.obtener(id_usuario)
            resultado.append({
                "usuario_id": id_usuario,
                "nombre_usuario": usuario.nombre if usuario else "Desconocido",
                "total_comentarios_recibidos": comentarios
            })
        return resultado

    def resumen_global(self):
        """
        Resumen de la actividad total en la comunidad.
        """
        posts = _repo_posts.listar_todos()
        total_usuarios = len(_repo_users.listar_todos())
        total_posts = len(posts)
        total_likes = sum(len(p.likes) for p in posts)
        total_comentarios = sum(len(p.comentarios) for p in posts)
        total_solicitudes = len(_repo_solicitudes.listar_todos())

        return {
            "usuarios_totales": total_usuarios,
            "posts_totales": total_posts,
            "likes_totales": total_likes,
            "comentarios_totales": total_comentarios,
            "solicitudes_totales": total_solicitudes
        }
