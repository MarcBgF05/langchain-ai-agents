# Splitters.

Todos los LLM tienen un "Context Windows" que es el límite procesamiento de datos o tokens pueda procesar el LLM. 
La cantidad de información que pueda asumir.

Otro problema que podrían encontrarse son los de eficiencia, así como almacenamiento y recuperación. 


Los splitters dividen la información. La idea es hacerlo de manera inteligente
```
RecursiveCharacterTextSpliter
```

## Embeddings 
¿ Qué son los embeddings ?

Es una representación numérica que captura el significado de un fragmento de texto. -> Vector de números, como huella
digital de ese texto que lo representa de manera univoca. Información o texta similares, quedan en un espacio vectorial cercano
en caso contrario quedan alejados en un espacio vectorial por separado. 

Los modelos de embeddings se manejan en cantidad de dimensiones. 