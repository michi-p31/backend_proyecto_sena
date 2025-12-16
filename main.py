from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # luego puedes hacerlo más seguro
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Base de datos ejemplo
biblioteca = [
    {"id": 1, "titulo": "Cien años de soledad", "autor": "Gabriel Garcia Marquez", "año": 1967},
    {"id": 2, "titulo": "El principito", "autor": "Antoine de Saint-Exupery", "año": 1943},
    {"id": 3, "titulo": "Don Quijote de la Mancha", "autor": "Miguel de Cervantes", "año": 1605},
    {"id": 4, "titulo": "1984", "autor": "George Orwell", "año": 1949},
    {"id": 5, "titulo": "La metamorfosis", "autor": "Franz Kafka", "año": 1915}
]

# GET 
@app.get("/libros")
def obtener_libros():
    return biblioteca

# POST 
@app.post("/libros")
def agregar_libro(libro: dict):
    # generar id cada que agregue un libro
    nuevo_id = len(biblioteca) + 1
    libro["id"] = nuevo_id
    biblioteca.append(libro)
    return {"mensaje": "Libro agregado", "libro": libro}

# PUT 
@app.put("/libros/{id}")
def actualizar_libro(id: int, libro_actualizado: dict):
    for i, libro in enumerate(biblioteca):
        if libro["id"] == id:
            libro_actualizado["id"] = id
            biblioteca[i] = libro_actualizado
            return {"mensaje": "Libro actualizado", "libro": libro_actualizado}
    return {"error": "Libro no encontrado"}

# DELETE
@app.delete("/libros/{id}")
def eliminar_libro(id: int):
    for i, libro in enumerate(biblioteca):
        if libro["id"] == id:
            eliminado = biblioteca.pop(i)
            return {"mensaje": "Libro eliminado", "libro": eliminado}
    return {"error": "Libro no encontrado"}
