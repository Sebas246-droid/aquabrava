"""Datos del dashboard del panel y contador de solicitudes nuevas en el menú."""
from datetime import timedelta

from django.urls import reverse
from django.utils import timezone
from django.utils.html import format_html

from .models import Experience, Guide, Inquiry, Package


def new_inquiries_badge(request):
    count = Inquiry.objects.filter(status=Inquiry.Status.NEW).count()
    return count or None


def dashboard_callback(request, context):
    now = timezone.now()
    month_start = now.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
    inquiries = Inquiry.objects.all()
    new = inquiries.filter(status=Inquiry.Status.NEW).count()
    changelist = reverse("admin:core_inquiry_changelist")

    kpis = [
        {"title": "Solicitudes nuevas", "value": new, "icon": "mark_email_unread",
         "hint": "Por contestar", "href": f"{changelist}?status__exact=new", "highlight": new > 0},
        {"title": "Solicitudes este mes", "value": inquiries.filter(created__gte=month_start).count(), "icon": "calendar_month",
         "hint": f"{inquiries.filter(created__gte=now - timedelta(days=7)).count()} en los últimos 7 días", "href": changelist},
        {"title": "Confirmadas", "value": inquiries.filter(status=Inquiry.Status.CONFIRMED).count(), "icon": "task_alt",
         "hint": "Reservas cerradas", "href": f"{changelist}?status__exact=confirmed"},
        {"title": "En catálogo", "value": Package.objects.filter(is_active=True).count() + Experience.objects.filter(is_active=True).count(),
         "icon": "travel_explore",
         "hint": f"{Package.objects.filter(is_active=True).count()} paquetes · {Experience.objects.filter(is_active=True).count()} experiencias",
         "href": reverse("admin:core_package_changelist")},
    ]

    status_class = {"new": "new", "contacted": "contacted", "confirmed": "confirmed", "closed": "closed"}
    recent = [
        {
            "url": reverse("admin:core_inquiry_change", args=[i.pk]),
            "name": i.name,
            "interest": str(i.interest) if i.interest else "Consulta general",
            "date": i.date,
            "guests": i.guests,
            "lang": i.language.upper(),
            "status": i.get_status_display(),
            "status_class": status_class.get(i.status, "closed"),
            "created": i.created,
        }
        for i in inquiries.select_related("experience", "package")[:8]
    ]

    shortcuts = [
        {"title": "Nuevo paquete", "icon": "luggage", "href": reverse("admin:core_package_add")},
        {"title": "Nueva experiencia", "icon": "sailing", "href": reverse("admin:core_experience_add")},
        {"title": "Nueva guía", "icon": "edit_note", "href": reverse("admin:core_guide_add")},
        {"title": "Ver sitio web", "icon": "open_in_new", "href": "/"},
    ]

    context.update({
        "kpis": kpis,
        "recent_inquiries": recent,
        "shortcuts": shortcuts,
        "guides_count": Guide.objects.filter(is_published=True).count(),
        "greeting": _greeting(now),
    })
    return context


def _greeting(now):
    hour = timezone.localtime(now).hour
    if hour < 12:
        return "Buenos días"
    if hour < 19:
        return "Buenas tardes"
    return "Buenas noches"
