# AGENTS.md

Proyecto de aprendizaje: gestor de gastos por terminal en Python, con comentarios y documentación en español. No hay `pyproject.toml`, `requirements.txt`, tests, linter ni `main.py`: no inventes comandos de build/test. Entorno verificado: Python 3.13.7 y CLI `sqlite3`.

## Entrypoints y trampas al importar

- `modulo_funciones_app.py` es la librería de funciones; `modulo_json.py` es el flujo modular actual: importa esa librería, lee/escribe `gastos.json`, pide input y lista/totaliza en código de nivel superior.
- `funciones_gestor_gastos.py` es el script monolítico original: al ejecutarlo (o importarlo) siembra 10 gastos, imprime resultados, pide dos respuestas y sobreescribe `gastos.json` y `gastos_input.json`. No lo importes para reutilizar funciones.
- `registrar_gasto`, `listar_gastos` y `calcular_total_gastos` reciben la lista como parámetro; `eliminar_gasto`, `eliminar_gasto_por_monto_y_categoria` y `filtrar_gastos_por_categoria` operan sobre el global `gastos` del módulo (vacío en `modulo_funciones_app.py`, sembrado en el monolito). Llamadas desde `modulo_json.py` no verán los gastos del JSON: pasa la lista o ajusta la firma.

## Comandos y verificación

- No hay suite de tests: verifica ejecutando el script con stdin o consultando la BD.
- `'n' | python modulo_json.py` (PowerShell) recorre el flujo sin registrar y sin escribir el JSON. `funciones_gestor_gastos.py` necesita dos `n` (por ejemplo ``"n`nn" | python funciones_gestor_gastos.py``) y aún así reescribe `gastos.json` con los gastos semilla.
- `sqlite3 BD_gestor.db ".schema"` y `sqlite3 BD_gestor.db "select ...;"` para inspeccionar; `.headers on` y `.mode table` son los ajustes usados en el diario para PowerShell.

## Datos y estado

- `gastos.json` y `gastos_input.json` son estado vivo, no fixtures: los scripts los reescriben. El índice de Git registra `gastos.JSON` con mayúscula; en Windows es el mismo archivo, no cambies la capitalización.
- `BD_gestor.db` (SQLite) tiene `categorias(id, nombre)`, `metodos_pago(id, nombre)` y `gastos(id, monto, descripcion, categoria_id, metodo_pago_id)`. `PRAGMA foreign_keys` está en `0` por defecto: activa `PRAGMA foreign_keys = ON` en cada conexión para probar FKs y verifica el valor devuelto (sqlite ejecuta PRAGMAs mal escritos sin avisar).
- El archivo `BD` (0 bytes) no es la base de datos; ignóralo.
- `__pycache__/*.pyc`, `BD_gestor.db` y el diario están versionados: espera `git status` sucio tras ejecutar o consultar, y no incluyas ese ruido en commits.

## Contexto del repo

- `requisitos .md` (nombre con espacio) es la spec; `revisión semanal/diario.md` (ruta acentuada) registra el cronograma y los objetivos actuales (SELECT/JOIN, debugger, FKs). Pon entre comillas esas rutas en PowerShell.
- `ejercicios/` son ejercicios del curso, no código de la app; no los refactorices.
- El diario menciona `main.py` para el debugger, pero ese archivo no existe: los puntos de partida reales son los dos scripts indicados arriba.
