# Respuestas Estructuradas.

Respuestas ajustadas a lo que buscamos. 

Outputparsers -> procesar la información como lo queramos. 
Resultado final tenga un formato claro y estructurado.

### Pydantic
Librería para validar y gestionar datos basado en modelos de Type Hints. Clases donde definiremos que datos 
se recebirán o en qué se transformarán los datos.

```
structured_llm = llm.with_structured_output()
```