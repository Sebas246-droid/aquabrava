import json

from django import template
from django.utils.html import escape
from django.utils.safestring import mark_safe

register = template.Library()


@register.filter
def guide_body(text):
    """Convierte el texto de una guía en HTML: '## ' = subtítulo, '- ' = lista, línea vacía = párrafo."""
    html, para, items = [], [], []

    def flush():
        if para:
            html.append("<p>" + "<br>".join(para) + "</p>")
            para.clear()
        if items:
            html.append("<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>")
            items.clear()

    for raw in (text or "").splitlines():
        line = raw.strip()
        if not line:
            flush()
        elif line.startswith("## "):
            flush()
            html.append(f"<h2>{escape(line[3:])}</h2>")
        elif line.startswith("- "):
            if para:
                flush()
            items.append(escape(line[2:]))
        else:
            if items:
                flush()
            para.append(escape(line))
    flush()
    return mark_safe("\n".join(html))


@register.simple_tag
def faq_schema(faqs):
    """JSON-LD de preguntas frecuentes: Google puede mostrarlas directo en los resultados."""
    data = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": f.question, "acceptedAnswer": {"@type": "Answer", "text": f.answer}}
            for f in faqs
        ],
    }
    dumped = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    return mark_safe(f'<script type="application/ld+json">{dumped}</script>')


@register.filter
def money(value):
    """Precio con formato mexicano: 18500 → 18,500 (igual en español e inglés)."""
    try:
        return f"{int(value):,}"
    except (TypeError, ValueError):
        return value
