import json
from pathlib import Path
from blog.modelos import Post, Usuario

RUTA_JSON = Path("datos") / "posts.json"

def cargar_posts():
    if not RUTA_JSON.exists():
        return []
    try:
        with open(RUTA_JSON, "r", encoding="utf-8") as f:
            data = json.load(f)
            
            lista_posts = []
            for item in data:
                datos_autor = item.get("autor", {})
                autor = Usuario(
                    nombre=datos_autor.get("nombre", "Sin autor"),
                    email=datos_autor.get("email", "")
                )
                
                post = Post(
                    id_post=item.get("id"),
                    titulo=item.get("titulo", ""),
                    contenido=item.get("contenido", ""),
                    autor=autor,
                    tags=item.get("tags", []),
                    estado=item.get("estado", "borrador")
                )
                lista_posts.append(post)
                
            return lista_posts
    except (json.JSONDecodeError, OSError):
        return []

def guardar_posts(lista_posts):
    RUTA_JSON.parent.mkdir(parents=True, exist_ok=True)
    with open(RUTA_JSON, "w", encoding="utf-8") as f:
        datos = [p.to_dict() for p in lista_posts]
        json.dump(datos, f, ensure_ascii=False, indent=4)
