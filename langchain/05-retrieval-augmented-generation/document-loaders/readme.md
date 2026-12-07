# RAG

Es una técnica que suple una de las limitaciones clave de los LLM, dado que su conocimiento es fijo hasta la fecha de su conocimiento
restrigngido a los datos que se entrenó. 

Rag es la técnica relevante para obtener información actual o de contexto que no se encuentra en el conjunto  de datos entrenado.


Una arquitectura RAG.
* Se debe disponer de un retrieval (Retriever)
* Los fragmentos encontrados se incorporarán al contexto del prompt, y se le enviará todo junto al LLM. 
* El llm recibirá todo junto, lo procesará y devolverá una generación.
* Se hace un postprocesamiento para verificar la información sea corecta y una citación de donde se encontró la información.