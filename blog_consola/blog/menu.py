def mostrar_menu():
    print("\n--- MENÚ DEL BLOG (POO + JSON) ---")
    print("1. Ver todos los posts")
    print("2. Buscar post por título")
    print("3. Filtrar posts por tag")
    print("4. Crear nuevo post")
    print("5. Salir")
    
    try:
        return int(input("Elegí una opción (1-5): "))
    except ValueError:
        return None
