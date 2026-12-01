from urllib.parse import quote

from django.conf import settings
from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.utils.translation import get_language
from django.utils.translation import gettext as _

from .forms import InquiryForm
from .models import Category, Experience, Guide, Testimonial


def _whatsapp_link(text):
    return f"https://wa.me/{settings.AQUABRAVA['whatsapp']}?text={quote(text)}"


def _handle_inquiry(request, experience=None):
    """Procesa el formulario de reserva. Devuelve (form, redirect_or_None)."""
    if request.method == "POST":
        form = InquiryForm(request.POST)
        if form.is_valid():
            inquiry = form.save(commit=False)
            if experience and not inquiry.experience:
                inquiry.experience = experience
            inquiry.language = get_language() or "es"
            inquiry.save()
            messages.success(
                request,
                _("Gracias, %(name)s. Recibimos tu solicitud y te contactaremos muy pronto.")
                % {"name": inquiry.name.split()[0]},
            )
            return form, redirect(request.path + "#reservar")
    else:
        form = InquiryForm(initial={"experience": experience.pk if experience else None})
    return form, None


def home(request):
    form, response = _handle_inquiry(request)
    if response:
        return response
    return render(request, "core/home.html", {
        "categories": Category.objects.all(),
        "featured": Experience.objects.filter(is_active=True, is_featured=True).select_related("category")[:6],
        "guides": Guide.objects.filter(is_published=True, is_featured=True)[:3],
        "testimonials": Testimonial.objects.filter(is_active=True)[:3],
        "form": form,
        "wa_link": _whatsapp_link(_("Hola Aqua Brava, quiero planear una experiencia en Yucatán.")),
    })


def experience_list(request):
    experiences = Experience.objects.filter(is_active=True).select_related("category")
    current = request.GET.get("categoria")
    if current:
        experiences = experiences.filter(category__slug=current)
    return render(request, "core/experience_list.html", {
        "experiences": experiences,
        "categories": Category.objects.all(),
        "current": current,
    })


def experience_detail(request, slug):
    experience = get_object_or_404(Experience.objects.select_related("category"), slug=slug, is_active=True)
    form, response = _handle_inquiry(request, experience)
    if response:
        return response
    related = (
        Experience.objects.filter(is_active=True, category=experience.category)
        .exclude(pk=experience.pk)[:3]
    )
    return render(request, "core/experience_detail.html", {
        "experience": experience,
        "related": related,
        "form": form,
        "wa_link": _whatsapp_link(_("Hola Aqua Brava, me interesa: %(title)s.") % {"title": experience.title}),
    })


def guide_list(request):
    return render(request, "core/guide_list.html", {
        "guides": Guide.objects.filter(is_published=True),
    })


def guide_detail(request, slug):
    guide = get_object_or_404(Guide, slug=slug, is_published=True)
    return render(request, "core/guide_detail.html", {
        "guide": guide,
        "experiences": guide.related_experiences.filter(is_active=True).select_related("category"),
        "faqs": guide.faqs.all(),
        "more": Guide.objects.filter(is_published=True).exclude(pk=guide.pk)[:3],
        "wa_link": _whatsapp_link(_("Hola Aqua Brava, leí la guía «%(title)s» y quiero más información.") % {"title": guide.title}),
    })


def about(request):
    return render(request, "core/about.html", {
        "testimonials": Testimonial.objects.filter(is_active=True)[:3],
    })


def contact(request):
    form, response = _handle_inquiry(request)
    if response:
        return response
    return render(request, "core/contact.html", {
        "form": form,
        "wa_link": _whatsapp_link(_("Hola Aqua Brava, quiero más información.")),
    })
