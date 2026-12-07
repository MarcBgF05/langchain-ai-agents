from pydantic import BaseModel 

# TODO: Acá podría agregar lo de Field. 
class Usuario(BaseModel):
    id: int 
    nombre: str
    activo: bool = True

data = {
    "id" : "123",
    "nombre": "Ana"
}

usuario = Usuario(**data) # proporcionamos la data al constructor de la clase.

print(usuario)
print(usuario.model_dump_json()) # Formato JSON. 

