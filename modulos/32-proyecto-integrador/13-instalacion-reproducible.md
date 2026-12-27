# 13 · Preparación local y recorrido inicial

Trabaja en copia del repositorio. Python 3.12 es versión ejecutada; las dependencias observadas se listan para reproducibilidad, no garantizan que el índice público todavía tenga las mismas ruedas ni que sean las más seguras. Verifica entorno y crea venv; en un ambiente autorizado, instalar con lock validado. El entorno de ejecución ya tenía las bibliotecas, no se instaló nada.

~~~bash
cd modulos/32-proyecto-integrador
python3 -m venv .venv
# Linux/macOS
source .venv/bin/activate
python -m pip install -r requirements-test.txt
python -m unittest discover -s tests -v
python -m app.demo
python -m app.ops
~~~

La demo crea un directorio temporal, SQLite y usuarios sintéticos, llama API por ASGI in-process y limpia fixtures al terminar. Resultado esperado: create 201, read 200, cross_tenant 404, intent 200, suppress 204, read_suppressed 404, restore RESTORE_PENDING, métricas 200, audit_verified true. No aparecen tokens ni nombres personales. La regresión de TLS abre puerto efímero loopback y se cierra.

Para sesión manual persistente, inicializa en directorio nuevo .lab32 y realiza pruebas únicamente con usuarios de fixture. Credenciales se escriben en archivo hermano .lab32-credentials.json privado, no enviarlo ni copiar a repo. Para trabajar con TLS, generar .lab32-tls, arrancar Uvicorn con bind 127.0.0.1 y certificados; el [runbook](runbooks/01-local.md) detalla comandos y cierre.
