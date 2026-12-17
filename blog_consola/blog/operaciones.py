def listar_posts(lista_posts):
    print("\n--- LISTADO DE POSTS ---")
    if not lista_posts:
        print("No hay posts registrados.")
        return
    for post in lista_posts:
        print(f"ID: {post.id} | Título: {post.titulo} | Autor: {post.autor.nombre} | Estado: {post.estado}")

def buscar_por_titulo(lista_posts, termino):
    encontrados = [p for p in lista_posts if termino.lower() in p.titulo.lower()]
    if encontrados:
        for post in encontrados:
            print(f"- [ID {post.id}] {post.titulo} ({post.estado})")
    else:
        print(f"No se encontraron posts que contengan: '{termino}'")

def filtrar_por_tag(lista_posts, tag):
    encontrados = [p for p in lista_posts if tag.lower() in [t.lower() for t in p.tags]]
    if encontrados:
        for post in encontrados:
            print(f"- [ID {post.id}] {post.titulo} | Tags: {post.tags}")
    else:
        print(f"No se encontraron posts con el tag: '{tag}'")
