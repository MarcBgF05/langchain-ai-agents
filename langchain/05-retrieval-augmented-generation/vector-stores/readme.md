# Bases de datos vectoriales

Es una db especializada en almacenar vectores. Embeddings implementados.  
Acá realizamos búsquedas por similitud. La idea es recuperar información que coíncide a nivel semántico
con la consulta que se está realizando.

Generlamente se usa para documentos Seguramente:
1. Se hacen splitters.
2. Los splitters se hacen embeddings.
3. Se indexa en una db vectorial, que por detrás usan modelos matemáticos para eficientizar la búsqueda. 

### Chroma
Chroma es una db vectorial opensource