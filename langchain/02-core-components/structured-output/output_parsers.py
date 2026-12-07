from pydantic import BaseModel 

# TODO: Field constraints can be added here.
class Usuario(BaseModel):
    id: int 
    nombre: str
    activo: bool = True

data = {
    "id" : "123",
    "nombre": "Ana"
}

usuario = Usuario(**data) # Pass dictionary fields to the class constructor.

print(usuario)
print(usuario.model_dump_json()) # JSON format.

