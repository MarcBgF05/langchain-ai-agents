# Componentes Core de LangChain

## Runnables
Los runnables son cualquier objeto dentro de LangChain que puedan invocarse. 
Es decir, tendrá 
``` .invoke()```
Este generará una salida a partir de entradas.

La | Nos permite ejecutarlos de manera secuencial. 

La función ```RunnableLambda``` nos permite convertir cualquier función que queramos en un objeto runnable. 

> Todas las "tools" deberían ser runnables.


### RunnableParallel
Dentro de los mecanismo de optimización es RunnableParallel. 

# Promptemplates.

### Chatprompttemplate
> No hice notas xD

## MessagePlaceholders.
Hasta el momento se pueden resolver un porcentaje alto de los problemas.
¿ qué sucede si en mi plantilla de prompt, en lugar de una varibale quiero introducir un historial de mensajes? .

Para ello podemos utilizar MessagePlaceholder. -> Listados de Mensajes. 


# In-Context Learning (ICL)
Es la capacidad de los modelos de lenguaje de aprender nuevas tareas o patrones simplemente proporcionándoles ejemplos dentro del mismo propmpt, sin necesidad de entrenar o ajustar el modelo. 

### Few-Shot examples. 
Son una técnica de ICL donde proporcionamos al modelo entre 2-10 ejemplos de la tarea que queremos que realice,
Estos ejemplos sirven como "entrenamiento instantaneo". 

## Plantillas con roles.
Para roles específicos están los 