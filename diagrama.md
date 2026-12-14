# Diagrama de arquitectura hexagonal

```mermaid
flowchart LR
    UI[Adaptador de entrada<br/>Flask / HTML] --> IN[Puerto de entrada<br/>TaskUseCasesPort]
    IN --> UC[Servicio de aplicación<br/>TaskService]
    UC --> D[Dominio<br/>Entidad Task]
    UC --> OUT[Puerto de salida<br/>TaskRepositoryPort]
    OUT --> DB[Adaptador de salida<br/>InMemoryTaskRepository]
    DB -. implementa .-> OUT
```

El adaptador web conoce los casos de uso. El servicio depende de un contrato de repositorio, no de una tecnología concreta de almacenamiento.
