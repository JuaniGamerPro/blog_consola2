from blog.modelos import Usuario, Post
from blog.almacenamiento import cargar_posts, guardar_posts
from blog.operaciones import listar_posts, buscar_por_titulo, filtrar_por_tag
from blog.menu import mostrar_menu

def main():
    posts = cargar_posts()

    while True:
        opcion = mostrar_menu()

        if opcion == 1:
            listar_posts(posts)

        elif opcion == 2:
            termino = input("Ingresá el texto a buscar en el título: ").strip()
            buscar_por_titulo(posts, termino)

        elif opcion == 3:
            tag = input("Ingresá el tag a filtrar: ").strip()
            filtrar_por_tag(posts, tag)

        elif opcion == 4:
            nuevo_id = max([p.id for p in posts], default=0) + 1
            print(f"\n--- Creando Post #{nuevo_id} ---")
            titulo = input("Título: ").strip()
            contenido = input("Contenido: ").strip()
            nombre_autor = input("Nombre del autor: ").strip()
            email_autor = input("Email del autor: ").strip()
            tags_texto = input("Tags (separados por coma): ").strip()
            tags = [t.strip() for t in tags_texto.split(",") if t.strip()]

            autor = Usuario(nombre_autor, email_autor)
            nuevo_post = Post(nuevo_id, titulo, contenido, autor, tags, "publicado")
            
            posts.append(nuevo_post)
            guardar_posts(posts)
            print("¡Post creado y guardado en JSON con éxito!")

        elif opcion == 5:
            guardar_posts(posts)
            print("\nCambios guardados. ¡Hasta luego!")
            break

        else:
            print("\nOpción no válida. Ingresá un número del 1 al 5.")

if __name__ == "__main__":
    main()
