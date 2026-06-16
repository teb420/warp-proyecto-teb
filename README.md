# Warp Proyecto TEB
Proyecto base con una CLI en Python para gestionar funcionalidades (features) de forma local.

## Objetivo y alcance
El objetivo del proyecto es ofrecer una base práctica para planificar y dar seguimiento al desarrollo:
- Registrar nuevas funcionalidades.
- Listar funcionalidades abiertas o todas.
- Marcar funcionalidades como completadas.
- Eliminar funcionalidades.

Los datos se guardan en un archivo JSON local (`data/features.json`).

## Funcionalidades implementadas
- `init`: inicializa el almacenamiento local.
- `add`: agrega una funcionalidad.
- `list`: lista funcionalidades abiertas.
- `list --all`: lista también las completadas.
- `done <id>`: marca una funcionalidad como completada.
- `remove <id>`: elimina una funcionalidad por ID.

## Estructura del proyecto
- `src/main.py`: CLI principal.
- `src/feature_manager.py`: lógica de almacenamiento y operaciones de features.
- `tests/test_feature_manager.py`: pruebas unitarias.
- `.gitignore`: exclusiones comunes y datos locales.
- `README.md`: documentación del proyecto.

## Requisitos
- Python 3.10+ (recomendado)

## Instalación
No se requieren dependencias externas por ahora.

## Uso
Desde la raíz del repositorio:

```bash
py -m src.main init
py -m src.main add "Autenticación" -d "Login y registro de usuarios"
py -m src.main list
py -m src.main done 1
py -m src.main list --all
```

## Pruebas
Ejecutar:

```bash
py -m unittest discover -s tests -p "test_*.py"
```

## Flujo básico con Git
```bash
git pull
git add .
git commit -m "Describe tu cambio"
git push
```
