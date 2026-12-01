# Aqua Brava — sitio web (Django)

## Arrancar en local
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env             # y pon DJANGO_DEBUG=1
python manage.py migrate
python manage.py seed            # categorías, experiencias y guías de ejemplo (ES + EN)
python manage.py createsuperuser # para entrar a /admin
python manage.py runserver 8765
```

## Idiomas
- Español en `/`, inglés en `/en/` (con URLs traducidas: `/en/experiences/`, `/en/guides/`…).
- **Contenido** (experiencias, guías, categorías, testimonios): en `/admin` cada registro tiene pestañas **ES / EN**. Si un campo en inglés queda vacío, se muestra el español.
- **Textos fijos del diseño**: `locale/en/LC_MESSAGES/django.po`. Después de editarlo: `python manage.py compilemessages -i .venv`.
- Si agregas textos nuevos en las plantillas: `python manage.py makemessages -l en -i ".venv/*" -i "admin_es/*"`, traduce y compila.

## Guías
`/admin` → Guías. En el contenido: `## ` al inicio de una línea = subtítulo, `- ` = lista, línea vacía = párrafo nuevo.
Cada guía tiene preguntas frecuentes (Google las puede mostrar en resultados), campos SEO y experiencias relacionadas para vender al final.

## Panel de administración
`/admin` usa el tema **Unfold** con los colores de la marca:
- **Inicio**: resumen de solicitudes nuevas, del mes y confirmadas, últimas solicitudes y accesos rápidos.
- **Solicitudes de reserva**: estatus con colores, filtros, botón para responder por WhatsApp y acciones para marcar varias como contactadas, confirmadas o cerradas.
- **Paquetes, experiencias y guías**: formulario en pestañas **Español / English / Ajustes**, más itinerario, galería o preguntas frecuentes en su propia pestaña.
- Los textos del tema en español están en `admin_es/locale/es/LC_MESSAGES/django.po`.

## Paquetes
`/admin` → Paquetes. Si dejas el precio vacío, el sitio muestra «Cotización a medida». El itinerario se captura día por día y las experiencias incluidas se muestran al final del paquete.

## Qué editar
- **WhatsApp / correo**: `AQUABRAVA` en `config/settings.py` (o variables `AQUABRAVA_WHATSAPP`, `AQUABRAVA_EMAIL`).
- **Logo**: reemplaza `static/img/logo.svg` por el oficial.
- **Solicitudes de reserva**: `/admin` → "Solicitudes de reserva" (incluye el idioma del cliente).
- **Sitemap para Google**: `/sitemap.xml` (dar de alta en Google Search Console al publicar).

## Producción (Railway)
El proyecto `aquabrava` en Railway tiene tres piezas:
- **web**: este repositorio. Cada push a `main` despliega solo.
- **Postgres**: base de datos (`DATABASE_URL=${{Postgres.DATABASE_URL}}`).
- **web-volume**: disco persistente montado en `/data`; las fotos del panel se guardan en `/data/media`.

`railway.json` y `gunicorn.conf.py` definen el despliegue:
1. **Al iniciar** (`gunicorn.conf.py`, antes de aceptar tráfico): `migrate` → `deploy_setup` (carga contenido inicial solo si la base está vacía y crea el superusuario de `DJANGO_SUPERUSER_*` si no existe) → `collectstatic`. Todo es idempotente y funciona con cualquier comando de inicio que empiece con `gunicorn`.
2. **Healthcheck**: `/healthz/`.

Variables del servicio web: `DATABASE_URL`, `DJANGO_SECRET_KEY`, `DJANGO_DEBUG=0`, `DJANGO_MEDIA_ROOT=/data/media`, `DJANGO_SUPERUSER_*`.
El dominio `*.up.railway.app` se agrega solo a `ALLOWED_HOSTS`. Con dominio propio agrega
`DJANGO_ALLOWED_HOSTS=aquabrava.mx,www.aquabrava.mx` y `DJANGO_CSRF_TRUSTED_ORIGINS=https://aquabrava.mx,https://www.aquabrava.mx`.

Después de publicar: da de alta `https://tudominio/sitemap.xml` en Google Search Console.
