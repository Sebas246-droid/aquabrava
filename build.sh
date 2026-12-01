#!/usr/bin/env bash
# Script de despliegue: se ejecuta en cada deploy.
set -o errexit

pip install -r requirements.txt
python manage.py collectstatic --noinput
python manage.py migrate --noinput

# Primer deploy: carga contenido de ejemplo solo si no hay experiencias
python manage.py shell -c "from core.models import Experience; import sys; sys.exit(0 if Experience.objects.exists() else 1)" \
  || python manage.py seed

# Crea el superusuario si se definieron las variables y aún no existe
if [ -n "$DJANGO_SUPERUSER_USERNAME" ] && [ -n "$DJANGO_SUPERUSER_PASSWORD" ]; then
  python manage.py createsuperuser --noinput 2>/dev/null || echo "Superusuario ya existe."
fi
