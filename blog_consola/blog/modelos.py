class Usuario:
    def __init__(self, nombre, email):
        self.nombre = nombre
        self.email = email

    def to_dict(self):
        return {
            "nombre": self.nombre,
            "email": self.email
        }


class Post:
    def __init__(self, id_post, titulo, contenido, autor, tags, estado):
        self.id = id_post
        self.titulo = titulo
        self.contenido = contenido
        self.autor = autor      
        self.tags = list(tags)     
        self.estado = estado

    def to_dict(self):
        return {
            "id": self.id,
            "titulo": self.titulo,
            "contenido": self.contenido,
            "autor": self.autor.to_dict() if isinstance(self.autor, Usuario) else self.autor,
            "tags": self.tags,
            "estado": self.estado
        }
