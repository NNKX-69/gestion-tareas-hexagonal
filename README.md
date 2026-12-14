# Gestión de tareas - Arquitectura hexagonal

## Estructura
- `domain/task.py`: entidad del dominio y reglas de validación.
- `application/task_service.py`: casos de uso de la aplicación.
- `application/ports/task_use_cases.py`: puerto de entrada.
- `application/ports/task_repository.py`: puerto de salida.
- `adapters/repository.py`: adaptador de salida con repositorio en memoria.
- `app.py`: adaptador de entrada web (rutas Flask).
- `templates/` y `static/`: presentación web.

## Ejecución
```bash
pip install -r requirements.txt
python app.py
```
Visita http://127.0.0.1:5001.

## Flujo
El adaptador web invoca los casos de uso. El servicio utiliza el puerto de repositorio y el adaptador en memoria implementa ese contrato. El dominio no depende de Flask ni de la interfaz.
