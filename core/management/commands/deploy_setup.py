"""Se ejecuta en cada deploy, después de migrate:
- Carga el contenido inicial solo si la base de datos está vacía.
- Crea el superusuario definido en DJANGO_SUPERUSER_* si aún no existe.
"""
import os

from django.contrib.auth import get_user_model
from django.core.management import call_command
from django.core.management.base import BaseCommand

from core.models import Experience


class Command(BaseCommand):
    help = "Preparación de la base de datos en cada deploy (idempotente)."

    def handle(self, *args, **opts):
        if not Experience.objects.exists():
            self.stdout.write("Base de datos vacía: cargando contenido inicial…")
            call_command("seed")
        else:
            self.stdout.write("Contenido existente: no se carga contenido inicial.")

        username = os.environ.get("DJANGO_SUPERUSER_USERNAME")
        password = os.environ.get("DJANGO_SUPERUSER_PASSWORD")
        email = os.environ.get("DJANGO_SUPERUSER_EMAIL", "")
        User = get_user_model()
        if username and password and not User.objects.filter(username=username).exists():
            User.objects.create_superuser(username=username, email=email, password=password)
            self.stdout.write(self.style.SUCCESS(f"Superusuario «{username}» creado."))
        self.stdout.write(self.style.SUCCESS("deploy_setup listo."))
