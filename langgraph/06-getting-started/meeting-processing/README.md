# Sistema de procesamiento de reuniones

Aplicación que recibe una transcripción, audio o vídeo de una reunión y genera participantes, temas, acciones, una minuta formal y un resumen ejecutivo.

## Arquitectura

El proyecto separa cuatro responsabilidades:

```text
main.py -> transcription.py -> notas de reunión -> workflow.py -> resultados
              |
           config.py
```

- `config.py`: carga y valida credenciales.
- `transcription.py`: utiliza Gemini Files API para multimedia.
- `workflow.py`: contiene el estado, nodos y grafo LangGraph.
- `main.py`: interfaz Tkinter, selección de archivo y presentación.
- `meeting_processor_langgraph.py`: versión monolítica original conservada como referencia.

La separación evita mezclar interfaz, configuración, transcripción y análisis. Permite cambiar el proveedor de transcripción sin reescribir el workflow.

## Estructura

```text
proy-sistema-procesamiento-meets/
├── .env
├── config.py
├── transcription.py
├── workflow.py
├── main.py
├── meeting_processor_langgraph.py
├── Simulacion_reunion.mp4
└── README.md
```

## Requisitos

- Python 3.10 o superior.
- `langgraph`.
- `langchain-google-genai`.
- `google-genai`.
- `python-dotenv`.
- Tkinter disponible en Python.
- Una clave válida de Gemini.

## Configuración

Crear `.env` dentro de esta carpeta:

```env
GEMINI_API_KEY=tu_clave_de_gemini
```

También se acepta `GOOGLE_API_KEY`. El archivo no debe publicarse ni subirse al repositorio.

## Ejecución

Desde la carpeta del proyecto:

```powershell
python main.py
```

El selector acepta audio (`.mp3`, `.wav`, `.m4a`), vídeo (`.mp4`, `.mov`, `.mkv`, `.webm`) y texto (`.txt`, `.md`). Los archivos multimedia se suben a Gemini; los de texto se leen localmente.

## Flujo de procesamiento

```text
START
  -> extract_participants
  -> identify_topics
  -> extract_actions
  -> generate_minutes
  -> create_summary
  -> END
```

Para multimedia, `transcribe_media` sube el archivo, espera a que Gemini termine de procesarlo, genera la transcripción y elimina el archivo remoto en un bloque `finally`.

## `config.py`

### `PROJECT_ROOT` y `ENV_PATH`

Calculan la carpeta del proyecto y la ruta absoluta de `.env`, sin depender del directorio actual de ejecución.

### `load_config() -> None`

Carga variables mediante `python-dotenv`. Requiere `GEMINI_API_KEY` o `GOOGLE_API_KEY`; si no encuentra ninguna, lanza `RuntimeError` antes de crear el modelo.

### `get_gemini_api_key() -> str`

Devuelve la clave de Gemini, priorizando `GEMINI_API_KEY`. Se conserva como utilidad para configuraciones explícitas futuras del cliente.

## `transcription.py`

### `MEDIA_EXTENSIONS`

Conjunto centralizado de extensiones multimedia soportadas. `main.py` lo usa para seleccionar la ruta de procesamiento.

### `transcribe_media(file_path: str) -> str`

Valida la existencia y tamaño del archivo, crea un cliente `google.genai.Client`, realiza `files.upload`, consulta el estado hasta `ACTIVE` o `FAILED`, y usa `gemini-3.5-flash` para transcribir en español. Comprueba que la respuesta no esté vacía y devuelve texto limpio.

El archivo subido se elimina en `finally`, incluso si la generación falla. Si la eliminación falla, se informa por consola sin ocultar el error principal.

## `workflow.py`

### `State`

Define el estado compartido del grafo:

```python
class State(TypedDict):
    notes: str
    participants: list[str]
    topics: list[str]
    action_items: list[str]
    minutes: str
    summary: str
```

Los nodos devuelven actualizaciones parciales; LangGraph conserva los campos no modificados.

### `llm`

Instancia `ChatGoogleGenerativeAI` con `gemini-3.5-flash-lite` y temperatura `0.3`. Se usa para análisis y generación.

### `ask(prompt: str) -> str`

Centraliza `llm.invoke`, valida que el contenido sea textual y no vacío, y lanza `RuntimeError` cuando la respuesta no es utilizable.

### `split_response(content: str, separator: str) -> list[str]`

Elimina marcadores Markdown, separa por comas, punto y coma o `|`, limpia guiones y espacios, y descarta elementos vacíos.

### `extract_participants(state: State) -> dict`

Solicita nombres separados por comas y actualiza `participants`.

### `identify_topics(state: State) -> dict`

Solicita entre tres y cinco temas separados por `;` y actualiza `topics`.

### `extract_actions(state: State) -> dict`

Solicita acciones separadas por `|`. Si no existen, devuelve `action_items` vacío.

### `generate_minutes(state: State) -> dict`

Combina participantes, temas, acciones y notas originales. Solicita una minuta formal de máximo 150 palabras y actualiza `minutes`.

### `create_summary(state: State) -> dict`

Genera un resumen de máximo 30 palabras usando el primer tema y el número de acciones. Actualiza `summary`.

### `create_workflow()`

Crea `StateGraph(State)`, registra los cinco nodos, conecta `START` y `END`, y devuelve el grafo compilado listo para `invoke`.

## `main.py`

### `display_results(result: dict, meeting_num: int = 1) -> None`

Imprime participantes, temas, acciones, minuta y resumen. Cuando no hay acciones, muestra un mensaje informativo.

### `main() -> None`

Carga la configuración, crea el workflow, abre el selector Tkinter, valida tamaño y extensión, transcribe o lee el archivo, comprueba que existan notas, construye el estado inicial, invoca el grafo y muestra el resultado.

## Funciones del código base original

`meeting_processor_langgraph.py` contiene la primera versión en un único archivo. Sus funciones son:

- `load_env()`, en `utils/env.py`: carga y valida `.env`.
- `extract_participants()`: extrae participantes.
- `identify_topics()`: extrae temas.
- `extract_actions()`: extrae acciones.
- `generate_minutes()`: crea la minuta.
- `create_summary()`: crea el resumen.
- `create_workflow()`: construye el grafo original.
- `transcribe_media_direct()`: transcribe multimedia.
- `process_meeting_notes()`: prepara el estado e invoca el grafo.
- `display_results()`: imprime resultados.

La función comentada de OpenAI Whisper se conserva intacta como referencia y no se usa en la versión modular.

## Estado inicial

```python
{
    "notes": "Texto de la reunión",
    "participants": [],
    "topics": [],
    "action_items": [],
    "minutes": "",
    "summary": "",
}
```

## Limitaciones

- El parseo depende de que el modelo respete separadores textuales.
- Etiquetar hablantes no garantiza diarización ni timestamps formales.
- El workflow realiza varias llamadas secuenciales y puede tener latencia o límites de cuota.
- No existe persistencia de resultados ni reanudación del grafo.
- La aplicación no guarda transcripciones ni minutas automáticamente.

## Referencias oficiales

- [LangGraph Graph API](https://docs.langchain.com/oss/python/langgraph/graph-api)
- [Gemini Files API](https://ai.google.dev/gemini-api/docs/files)
- [Gemini file input methods](https://ai.google.dev/gemini-api/docs/file-input-methods)
- [Modelos Gemini](https://ai.google.dev/gemini-api/docs/models)
