from django.db import models
from django.urls import reverse
from django.utils import timezone
from django.utils.translation import gettext_lazy as _


class SiteConfig(models.Model):
    """Datos de contacto editables desde el panel (un solo registro)."""
    whatsapp = models.CharField("WhatsApp", max_length=20, blank=True,
                                help_text="Con lada de país, solo números. Ej. 5219991234567 (52 = México, 1 = celular).")
    email = models.EmailField("correo de contacto", blank=True)
    instagram = models.URLField("Instagram", blank=True, default="https://www.instagram.com/aquabrava.mx/")
    location = models.CharField("ubicación", max_length=80, blank=True, default="Progreso, Yucatán")

    class Meta:
        verbose_name = "configuración del sitio"
        verbose_name_plural = "configuración del sitio"

    def __str__(self):
        return "Configuración del sitio"

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def load(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj


class Category(models.Model):
    name = models.CharField("nombre", max_length=80)
    slug = models.SlugField(unique=True)
    tagline = models.CharField("frase corta", max_length=160, blank=True)
    icon = models.CharField("ícono", max_length=20, blank=True, help_text="Nombre del ícono: kite, wave, map, yacht, house")
    order = models.PositiveSmallIntegerField("orden", default=0)

    class Meta:
        ordering = ["order", "name"]
        verbose_name = "categoría"
        verbose_name_plural = "categorías"

    def __str__(self):
        return self.name


class Experience(models.Model):
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name="experiences", verbose_name="categoría")
    title = models.CharField("título", max_length=140)
    slug = models.SlugField("dirección web", unique=True, help_text="Se llena sola con el título. Evita cambiarla una vez publicada.")
    subtitle = models.CharField("subtítulo", max_length=200, blank=True)
    summary = models.TextField("resumen", max_length=400, help_text="2 o 3 líneas. Se muestra en la tarjeta y al inicio de la página.")
    description = models.TextField("descripción", blank=True)
    highlights = models.TextField("qué incluye", blank=True, help_text="Un elemento por línea")
    image = models.ImageField("foto principal", upload_to="experiences/", blank=True,
                              help_text="Foto horizontal de buena calidad (mínimo 1600 px de ancho). Se usa en la tarjeta y en la portada.")
    price_from = models.DecimalField("precio desde (MXN)", max_digits=10, decimal_places=0, null=True, blank=True,
                                     help_text="Solo el número, sin comas ni $. Ej. 3500. Déjalo vacío para mostrar «Cotización a medida».")
    price_unit = models.CharField("el precio es…", max_length=40, blank=True, default="por persona",
                                  help_text="Aparece junto al precio. Ej. por persona, por grupo, por noche.")
    duration = models.CharField("duración", max_length=60, blank=True, help_text="Ej. 3 horas, medio día, por noche.")
    capacity = models.CharField("capacidad", max_length=60, blank=True, help_text="Ej. 1–2 personas, hasta 12 personas.")
    location = models.CharField("ubicación", max_length=120, blank=True, default="Progreso, Yucatán")
    is_featured = models.BooleanField("destacada en inicio", default=False, help_text="Aparece en la página principal.")
    is_active = models.BooleanField("publicada", default=True, help_text="Desmárcala para ocultarla del sitio sin borrarla.")
    order = models.PositiveSmallIntegerField("orden", default=0, help_text="Número menor = aparece primero.")
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["order", "-created"]
        verbose_name = "experiencia"
        verbose_name_plural = "experiencias"

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("core:experience_detail", args=[self.slug])

    @property
    def highlight_list(self):
        return [h.strip() for h in self.highlights.splitlines() if h.strip()]


class GalleryImage(models.Model):
    experience = models.ForeignKey(Experience, on_delete=models.CASCADE, related_name="gallery")
    image = models.ImageField("imagen", upload_to="gallery/")
    caption = models.CharField("pie de foto", max_length=140, blank=True)
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["order"]
        verbose_name = "foto de galería"
        verbose_name_plural = "galería"


class Testimonial(models.Model):
    author = models.CharField("nombre", max_length=80)
    origin = models.CharField("de dónde viene", max_length=80, blank=True)
    quote = models.TextField("testimonio")
    experience = models.ForeignKey(Experience, on_delete=models.SET_NULL, null=True, blank=True)
    rating = models.PositiveSmallIntegerField(default=5)
    is_active = models.BooleanField("publicado", default=True)

    class Meta:
        verbose_name = "testimonio"
        verbose_name_plural = "testimonios"

    def __str__(self):
        return f"{self.author} — {self.quote[:40]}"


class Package(models.Model):
    """Paquete: varias experiencias combinadas en una sola oferta con itinerario."""
    title = models.CharField("título", max_length=140)
    slug = models.SlugField("dirección web", unique=True, help_text="Se llena sola con el título. Evita cambiarla una vez publicado.")
    subtitle = models.CharField("subtítulo", max_length=200, blank=True)
    summary = models.TextField("resumen", max_length=400, help_text="2 o 3 líneas. Se muestra en la tarjeta del paquete.")
    description = models.TextField("descripción", blank=True)
    includes = models.TextField("qué incluye", blank=True, help_text="Un elemento por línea")
    cover = models.ImageField("foto de portada", upload_to="packages/", blank=True,
                              help_text="Foto horizontal de buena calidad (mínimo 1600 px de ancho).")
    experiences = models.ManyToManyField(Experience, blank=True, related_name="packages", verbose_name="experiencias incluidas",
                                         help_text="Se muestran al final del paquete para que el cliente las conozca.")
    duration = models.CharField("duración", max_length=60, blank=True, help_text="Ej. 3 días / 2 noches")
    capacity = models.CharField("capacidad", max_length=60, blank=True)
    price_from = models.DecimalField("precio desde (MXN)", max_digits=10, decimal_places=0, null=True, blank=True,
                                     help_text="Precio total del paquete. Solo el número, ej. 18500. Déjalo vacío para mostrar «Cotización a medida».")
    is_featured = models.BooleanField("destacado en inicio", default=True, help_text="Aparece en la página principal.")
    is_active = models.BooleanField("publicado", default=True, help_text="Desmárcalo para ocultarlo del sitio sin borrarlo.")
    order = models.PositiveSmallIntegerField("orden", default=0, help_text="Número menor = aparece primero.")
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["order", "-created"]
        verbose_name = "paquete"
        verbose_name_plural = "paquetes"

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("core:package_detail", args=[self.slug])

    @property
    def include_list(self):
        return [h.strip() for h in self.includes.splitlines() if h.strip()]


class PackageDay(models.Model):
    package = models.ForeignKey(Package, on_delete=models.CASCADE, related_name="days")
    day = models.PositiveSmallIntegerField("día", default=1)
    title = models.CharField("título", max_length=140)
    description = models.TextField("descripción", blank=True)

    class Meta:
        ordering = ["day"]
        verbose_name = "día del itinerario"
        verbose_name_plural = "itinerario"

    def __str__(self):
        return f"Día {self.day}: {self.title}"


class Inquiry(models.Model):
    class Status(models.TextChoices):
        NEW = "new", "Nueva"
        CONTACTED = "contacted", "Contactado"
        CONFIRMED = "confirmed", "Confirmada"
        CLOSED = "closed", "Cerrada"

    experience = models.ForeignKey(Experience, on_delete=models.SET_NULL, null=True, blank=True, verbose_name=_("experiencia"))
    package = models.ForeignKey(Package, on_delete=models.SET_NULL, null=True, blank=True, verbose_name=_("paquete"))
    name = models.CharField(_("nombre"), max_length=120)
    email = models.EmailField(_("correo"))
    phone = models.CharField(_("teléfono / WhatsApp"), max_length=40)
    date = models.DateField(_("fecha deseada"), null=True, blank=True)
    guests = models.PositiveSmallIntegerField(_("personas"), default=2)
    message = models.TextField(_("mensaje"), blank=True)
    language = models.CharField("idioma del cliente", max_length=5, default="es", editable=False)
    status = models.CharField("estatus", max_length=12, choices=Status.choices, default=Status.NEW)
    created = models.DateTimeField("recibida", auto_now_add=True)

    class Meta:
        ordering = ["-created"]
        verbose_name = "solicitud"
        verbose_name_plural = "solicitudes de reserva"

    def __str__(self):
        return f"{self.name} · {self.package or self.experience or 'General'}"

    @property
    def interest(self):
        return self.package or self.experience


class Guide(models.Model):
    """Guías de viaje: contenido útil y permanente que atrae búsquedas y lleva a reservar."""
    title = models.CharField("título", max_length=160)
    slug = models.SlugField("dirección web", unique=True, help_text="Se llena sola con el título. Evita cambiarla una vez publicada.")
    excerpt = models.TextField("resumen", max_length=300, help_text="Aparece en la tarjeta y en Google si no hay descripción SEO.")
    cover = models.ImageField("foto de portada", upload_to="guides/", blank=True, help_text="Foto horizontal (mínimo 1600 px de ancho).")
    body = models.TextField(
        "contenido",
        help_text="Texto normal. Usa '## ' al inicio de una línea para un subtítulo y '- ' para listas. Deja una línea vacía entre párrafos.",
    )
    related_experiences = models.ManyToManyField(Experience, blank=True, related_name="guides", verbose_name="experiencias relacionadas")
    seo_title = models.CharField("título para Google", max_length=70, blank=True)
    seo_description = models.CharField("descripción para Google", max_length=160, blank=True)
    reading_minutes = models.PositiveSmallIntegerField("minutos de lectura", default=5)
    is_featured = models.BooleanField("destacada en inicio", default=False)
    is_published = models.BooleanField("publicada", default=True)
    published_at = models.DateTimeField("fecha de publicación", default=timezone.now)
    updated = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-published_at"]
        verbose_name = "guía"
        verbose_name_plural = "guías"

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("core:guide_detail", args=[self.slug])


class GuideFAQ(models.Model):
    guide = models.ForeignKey(Guide, on_delete=models.CASCADE, related_name="faqs")
    question = models.CharField("pregunta", max_length=200)
    answer = models.TextField("respuesta")
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["order"]
        verbose_name = "pregunta frecuente"
        verbose_name_plural = "preguntas frecuentes"

    def __str__(self):
        return self.question
