Sistema de Blog por Consola

Gestión de posts, estructurado mediante paquetes y módulos para asegurar escalabilidad y separación de responsabilidades.

Estructura del Proyecto

blog_consola/
│
├── main.py                  Punto de entrada de la aplicación
├── README.md                Documentación del proyecto
│
└── blog/                    Paquete principal
    ├── __init__.py          Inicializador del paquete
    ├── datos.py             Estructuras de datos iniciales
    ├── menu.py              Interfaz de consola y manejo de opciones
    ├── operaciones.py       Lógica de búsqueda, filtrado y listado
    └── validaciones.py      Reglas y validación de integridad de los posts

Funcionalidades

1. Listar posts: muestra el listado con ID, título, autor y estado.
2. Buscar por título: filtra coincidencias parciales por texto ingresado.
3. Filtrar por tag: lista los posts asociados a una etiqueta específica.
4. Validar posts: verifica la presencia de claves obligatorias, tipos de datos y estados permitidos.

Ejecución

Para ejecutar el programa, abrí la terminal en la carpeta raíz del proyecto y ejecutá:

python main.py

