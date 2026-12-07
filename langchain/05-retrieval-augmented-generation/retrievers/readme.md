# Retrievers 

Dada una consulta, busccará y retornará un conjunto de documentos relevantes. 
Encapsulan la lógica de búsqueda para que el resto de la app no se preocupe de como se recupera la información
el input es de la K de elementos que quieren comparar la búsqueda.


los loaders, es en la parte inicial para cargar los documentos que formaraán parte como nuestra db de conocimiento, procesandolos
donde su input son los documentos

Un retriever en LangChain es una interfaz que recibe una consulta en lenguaje natural y devuelve documentos relevantes. A diferencia de los vector stores, los retrievers no necesitan almacenar documentos, solo recuperarlos. Esta abstracción permite crear sistemas de recuperación flexibles y modulares que se adaptan a diferentes necesidades.

### MultiQueryRetriever.
Reformula una consulta en variantes, lanzando búsquedas en el vector store por cada una de las variantes, usando el retriever 
crerado.
Los duplicados los elimina y filtra la información.

El MultiQueryRetriever aborda las limitaciones de la búsqueda por similitud basada en distancia generando múltiples "perspectivas" alternativas de tu consulta original. En lugar de hacer una sola búsqueda, utiliza un LLM para crear varias versiones de la misma pregunta y luego combina los resultados.

Para abordar consultas con multiplesposibles respuestas

###  ContextualCompressionRetriever
Uno de los desafíos con la recuperación es que normalmente no conoces las consultas específicas que enfrentará tu sistema de almacenamiento de documentos cuando ingieres datos al sistema. Esto significa que la información más relevante para una consulta puede estar enterrada en un documento con mucho texto irrelevante.

* Reduce costos por llamada a LLM.
* Mejora la calidad de las respuestas al proporcionar contexto más preciso
* Permite pasar más documentos relevantes dentro del límite de tokens

### EnsembleRetriever:
La potencia del híbrido

El EnsembleRetriever soporta la combinación de resultados de múltiples retrievers. Los EnsembleRetrievers reordenan los resultados de los retrievers constituyentes basándose en el algoritmo de Fusión de Ranking Recíproco.

por qué es efectivo

* BM25: Excelente para coincidencias exactas de palabras clave

* Vector Search: Superior para similitud semántica

* Fusión: Combina las fortalezas de ambos enfoques

Casos de uso ideales

* Búsquedas que requieren tanto precisión léxica como semántica

* Documentos técnicos con terminología específica

* Sistemas de búsqueda empresarial

###  ParentDocumentRetriever: Precisión con Contexto
El equilibrio perfecto

El ParentDocumentRetriever logra ese equilibrio dividiendo y almacenando pequeños trozos de datos. Durante la recuperación, primero obtiene los trozos pequeños pero luego busca los IDs padre de esos trozos y devuelve esos documentos más grandes.


Ventajas clave

* Embeddings precisos: Los chunks pequeños crean embeddings más representativos

* Contexto completo: Devuelve documentos padre con contexto suficiente

* Flexibilidad: Puedes ajustar el tamaño de chunks padre e hijo independientemente

### SelfQueryRetriever: Búsqueda Estructurada Inteligente
SelfQueryRetriever utilizará un LLM para generar una consulta que es potencialmente estructurada, por ejemplo, puede construir filtros para la recuperación además de la selección habitual dirigida por similitud semántica.

Casos de uso

* Bases de datos con metadatos ricos

* Consultas que combinan contenido y filtros

* Sistemas que requieren búsqueda estructurada automática

### TimeWeightedVectorStoreRetriever: Memoria que Desvanece
Para información sensible al tiempo

Este retriever asigna mayor importancia a documentos más recientes, simulando cómo funciona la memoria humana.

##  Técnicas Avanzadas y Combinaciones

* Retrieval con Reranking
* Retrieval MMR (Maximum Marginal Relevance)