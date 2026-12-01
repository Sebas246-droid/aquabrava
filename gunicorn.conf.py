"""Configuración de Gunicorn (se carga sola desde la raíz del proyecto).

En Railway, antes de aceptar tráfico, prepara la base de datos y los estáticos.
Así funciona aunque el comando de inicio del servicio sea solo `gunicorn ...`.
"""
import os
import subprocess
import sys

workers = int(os.environ.get("WEB_CONCURRENCY", "3"))
timeout = 60
accesslog = "-"
errorlog = "-"

DEPLOY_TASKS = (
    ["migrate", "--noinput"],
    ["deploy_setup"],
    ["collectstatic", "--noinput"],
)


def on_starting(server):
    if not (os.environ.get("RAILWAY_ENVIRONMENT") or os.environ.get("RUN_DEPLOY_TASKS") == "1"):
        return
    for args in DEPLOY_TASKS:
        server.log.info("Deploy: manage.py %s", " ".join(args))
        subprocess.run([sys.executable, "manage.py", *args], check=True)
