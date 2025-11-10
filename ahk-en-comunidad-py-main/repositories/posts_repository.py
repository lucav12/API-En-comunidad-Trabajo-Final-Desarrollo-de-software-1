from entities.post import Post
from datetime import datetime

class PostsRepository:
    def __init__(self):
        self._posts = {}
        self._next_id = 1

    def next_id(self):
        current_id = self._next_id
        self._next_id += 1
        return current_id

    def guardar(self, post: Post):
        self._posts[post.id] = post
        return post

    def obtener(self, id_post: int):
        return self._posts.get(int(id_post))

    def listar_por_usuario(self, id_usuario: int):
        return [p for p in self._posts.values() if p.id_usuario == id_usuario]

    def listar_todos(self):
        return list(self._posts.values())
