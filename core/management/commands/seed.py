"""Carga el catálogo inicial de Aqua Brava en español e inglés.  Uso: python manage.py seed"""
from django.core.management.base import BaseCommand

from core.models import Category, Experience, Guide, GuideFAQ, Package, PackageDay

# Los valores con dos idiomas van como (español, inglés)
CATEGORIES = [
    ("kitesurf", "kite", ("Kitesurf", "Kitesurfing"), ("Domina el viento del Golfo de México", "Master the Gulf of Mexico winds")),
    ("aguas-abiertas", "wave", ("Aguas abiertas", "Open water"), ("Nado y travesías en mar abierto", "Open-water swims and crossings")),
    ("tours", "map", ("Tours", "Tours"), ("Cenotes, ría y haciendas del Yucatán", "Cenotes, estuaries and Yucatán haciendas")),
    ("yates", "yacht", ("Renta de yates", "Yacht charters"), ("El mar turquesa, solo para ti", "The turquoise sea, all to yourself")),
    ("hospedaje", "house", ("Hospedaje", "Stays"), ("Casas frente al mar en la costa yucateca", "Beachfront homes on the Yucatán coast")),
]

EXPERIENCES = [
    dict(slug="kitesurf-iniciacion", cat="kitesurf", featured=True, order=1,
         title=("Kitesurf · Primeros vuelos", "Kitesurfing · First flights"),
         subtitle=("Clase privada para principiantes", "Private lesson for beginners"),
         summary=("Aprende a controlar la cometa y a dar tus primeros bordes con instructores certificados en las aguas planas de Progreso.",
                  "Learn to control the kite and ride your first tacks with certified instructors on Progreso's flat waters."),
         description=("Una introducción completa al kitesurf: seguridad, montaje del equipo, control de la cometa en tierra y en agua, body drag y waterstart. Grupos reducidos con radio-casco y equipo de última generación.",
                      "A complete introduction to kitesurfing: safety, rigging, kite control on land and in the water, body drag and waterstart. Small groups with radio helmets and top-of-the-line gear."),
         highlights=("Instructor certificado\nEquipo completo incluido\nRadio-casco de comunicación\nFotos y video de tu sesión",
                     "Certified instructor\nAll gear included\nRadio helmet communication\nPhotos and video of your session"),
         duration=("3 horas", "3 hours"), capacity=("1–2 personas", "1–2 people")),
    dict(slug="kitesurf-downwinder", cat="kitesurf", featured=True, order=2,
         title=("Downwinder de la costa", "Coastal downwinder"),
         subtitle=("Para riders con nivel intermedio", "For intermediate riders"),
         summary=("Recorre la costa esmeralda a favor del viento con lancha de apoyo y guía experto.",
                  "Ride the emerald coast with the wind at your back, a support boat and an expert guide."),
         description=("Una travesía downwind por la costa de Yucatán con embarcación de soporte, hidratación y snacks a bordo. Ideal para riders independientes que buscan una aventura distinta.",
                      "A downwind journey along the Yucatán coast with a support boat, hydration and snacks on board. Ideal for independent riders looking for something different."),
         highlights=("Lancha de apoyo\nGuía rider experto\nSnacks e hidratación\nRegreso en transporte",
                     "Support boat\nExpert rider guide\nSnacks and hydration\nReturn transport"),
         duration=("Medio día", "Half day"), capacity=("Hasta 6 riders", "Up to 6 riders")),
    dict(slug="nado-aguas-abiertas-amanecer", cat="aguas-abiertas", featured=True, order=3,
         title=("Nado al amanecer", "Sunrise swim"),
         subtitle=("Aguas abiertas con acompañamiento", "Guided open-water swimming"),
         summary=("Sesiones de nado en mar abierto con kayak de seguridad y coach, mientras el sol sale sobre el Golfo.",
                  "Open-water sessions with a safety kayak and coach as the sun rises over the Gulf."),
         description=("Entrenamiento técnico y de orientación en mar abierto. Adaptamos distancias a tu nivel: desde tu primera vez en el mar hasta preparación para travesías.",
                      "Technique and navigation training in open water. Distances adapted to your level, from your first time in the sea to preparing for crossings."),
         highlights=("Coach de natación\nKayak de seguridad\nBoya de nado incluida\nPlan adaptado a tu nivel",
                     "Swim coach\nSafety kayak\nSwim buoy included\nPlan tailored to your level"),
         duration=("90 minutos", "90 minutes"), capacity=("1–8 personas", "1–8 people")),
    dict(slug="tour-cenotes-hacienda", cat="tours", featured=True, order=4,
         title=("Cenotes secretos & hacienda", "Hidden cenotes & hacienda"),
         subtitle=("Un día por el Yucatán profundo", "A day in the heart of Yucatán"),
         summary=("Cenotes poco visitados, comida yucateca de autor y una hacienda henequenera restaurada. Transporte privado incluido.",
                  "Off-the-beaten-path cenotes, signature Yucatecan cuisine and a restored henequen hacienda. Private transport included."),
         description=("Un recorrido privado y sin prisas por el interior de Yucatán. Nadamos en cenotes fuera de las rutas masivas y cerramos con una comida en hacienda.",
                      "A private, unhurried journey through inland Yucatán. We swim in cenotes away from the crowds and finish with lunch at a hacienda."),
         highlights=("Transporte privado\nGuía bilingüe\nComida yucateca\nAccesos incluidos",
                     "Private transport\nBilingual guide\nYucatecan lunch\nEntrance fees included"),
         duration=("Día completo", "Full day"), capacity=("2–10 personas", "2–10 people")),
    dict(slug="tour-ria-flamencos", cat="tours", order=5,
         title=("Ría y flamencos", "Estuary & flamingos"),
         subtitle=("Manglares y fauna de la costa", "Mangroves and coastal wildlife"),
         summary=("Navega entre manglares y observa colonias de flamenco rosa en su hábitat natural.",
                  "Glide through the mangroves and watch pink flamingo colonies in their natural habitat."),
         description=("Paseo en lancha por la ría con guía naturalista, observación de aves y parada en ojo de agua dulce.",
                      "Boat ride through the estuary with a naturalist guide, birdwatching and a stop at a freshwater spring."),
         highlights=("Lancha privada\nGuía naturalista\nBinoculares\nAgua y fruta fresca",
                     "Private boat\nNaturalist guide\nBinoculars\nWater and fresh fruit"),
         duration=("5 horas", "5 hours"), capacity=("2–8 personas", "2–8 people")),
    dict(slug="traslado-aeropuerto-merida-progreso", cat="tours", order=6,
         title=("Traslado privado Aeropuerto de Mérida – Progreso", "Private transfer Mérida Airport – Progreso"),
         subtitle=("Te recogemos al aterrizar", "We pick you up when you land"),
         summary=("Chofer esperándote en la sala de llegadas, vehículo con aire acondicionado y agua fría. Directo a tu hospedaje en la costa.",
                  "A driver waiting for you at arrivals, an air-conditioned vehicle and cold water. Straight to your stay on the coast."),
         description=("Olvídate de taxis y apps al llegar. Monitoreamos tu vuelo, te esperamos con tu nombre en la sala de llegadas del Aeropuerto Internacional de Mérida y te llevamos directo a Progreso, Chicxulub o Telchac. También hacemos el regreso y traslados desde el centro de Mérida.",
                      "Forget about taxis and apps when you land. We track your flight, wait for you with a name sign at Mérida International Airport arrivals and drive you straight to Progreso, Chicxulub or Telchac. Return trips and pickups from downtown Mérida are also available."),
         highlights=("Monitoreo de tu vuelo\nRecepción con letrero\nVehículo con A/C\nAgua y espacio para equipaje",
                     "Flight tracking\nMeet & greet with name sign\nAir-conditioned vehicle\nWater and luggage space"),
         duration=("45–60 minutos", "45–60 minutes"), capacity=("1–6 pasajeros", "1–6 passengers"),
         location=("Aeropuerto de Mérida → Progreso", "Mérida Airport → Progreso")),
    dict(slug="yate-atardecer", cat="yates", featured=True, order=7,
         title=("Yate privado al atardecer", "Private sunset yacht"),
         subtitle=("Golden hour en el Golfo", "Golden hour on the Gulf"),
         summary=("Zarpa desde Progreso con capitán y tripulación, bebidas y una puesta de sol que no vas a olvidar.",
                  "Set sail from Progreso with a captain and crew, drinks and a sunset you won't forget."),
         description=("Experiencia privada a bordo con capitán, tripulación, barra libre de bebidas y botanas gourmet. Perfecta para celebraciones, propuestas o simplemente desconectar.",
                      "A private experience on board with captain, crew, open bar and gourmet bites. Perfect for celebrations, proposals or simply unplugging."),
         highlights=("Capitán y tripulación\nBebidas y botanas gourmet\nMúsica a bordo\nSnorkel opcional",
                     "Captain and crew\nDrinks and gourmet bites\nMusic on board\nOptional snorkeling"),
         duration=("3 horas", "3 hours"), capacity=("Hasta 12 personas", "Up to 12 guests")),
    dict(slug="yate-pesca-snorkel", cat="yates", order=8,
         title=("Día de mar: pesca & snorkel", "Day at sea: fishing & snorkeling"),
         subtitle=("Jornada completa en altamar", "A full day offshore"),
         summary=("Pesca deportiva, snorkel y comida a bordo con lo que el mar nos regale.",
                  "Sport fishing, snorkeling and lunch on board with the catch of the day."),
         description=("Un día completo en el Golfo con equipo de pesca, snorkel y chef a bordo para preparar ceviche fresco.",
                      "A full day on the Gulf with fishing gear, snorkeling and a chef on board preparing fresh ceviche."),
         highlights=("Equipo de pesca\nSnorkel\nCeviche a bordo\nHielera y bebidas",
                     "Fishing gear\nSnorkeling\nCeviche on board\nCooler and drinks"),
         duration=("8 horas", "8 hours"), capacity=("Hasta 10 personas", "Up to 10 guests")),
    dict(slug="casa-frente-al-mar", cat="hospedaje", featured=True, order=9,
         title=("Casa frente al mar", "Beachfront house"),
         subtitle=("Pies en la arena", "Toes in the sand"),
         summary=("Casa privada sobre la playa, con terraza, alberca y acceso directo al mar. El punto de partida perfecto para todo lo demás.",
                  "A private house right on the beach with a terrace, pool and direct sea access. The perfect base for everything else."),
         description=("Una casa diseñada para desconectarse: recámaras amplias, cocina equipada, terraza con vista al mar y acceso directo a la playa. Combínala con clases de kitesurf o un día en yate.",
                      "A house designed for unplugging: spacious bedrooms, a fully equipped kitchen, an ocean-view terrace and direct beach access. Pair it with kitesurfing lessons or a day on a yacht."),
         highlights=("Acceso directo a la playa\nAlberca privada\nWi-Fi y A/C\nConcierge de experiencias",
                     "Direct beach access\nPrivate pool\nWi-Fi and A/C\nExperience concierge"),
         duration=("Por noche", "Per night"), capacity=("Hasta 8 huéspedes", "Up to 8 guests")),
]

GUIDE_BODY_ES = """Progreso es el puerto de Mérida y la playa más cercana a la capital yucateca. Llegar es sencillo: vuelas a Mérida y en menos de una hora estás frente al mar. Aquí te contamos todas las opciones.

## 1. Vuela al Aeropuerto Internacional de Mérida (MID)
El aeropuerto de Mérida es la puerta de entrada a Progreso. Hay vuelos directos diarios desde Ciudad de México y conexiones desde otras ciudades del país. Si vienes de Estados Unidos o Canadá, puedes encontrar vuelos directos según la temporada o conectar vía Ciudad de México.
- Compara precios en buscadores de vuelos y revisa varias aerolíneas: las tarifas cambian mucho según la fecha.
- Las mejores tarifas suelen encontrarse reservando con anticipación y evitando puentes y vacaciones.
- Si tu destino final es la costa, no necesitas hospedarte en Mérida: puedes ir directo a Progreso.

## 2. Del aeropuerto a Progreso
El aeropuerto está al sur de Mérida y Progreso al norte, así que el trayecto cruza la ciudad por el periférico y luego toma la carretera Mérida–Progreso. Calcula entre 45 y 60 minutos según el tráfico.

## Opción A: traslado privado (la más cómoda)
Te esperamos en la sala de llegadas con tu nombre, monitoreamos tu vuelo por si se retrasa y te llevamos directo a tu casa en la playa. Ideal si viajas en familia, con equipo de kite o llegas de noche.

## Opción B: renta de auto
Hay arrendadoras en el mismo aeropuerto. Es buena opción si quieres moverte por tu cuenta a cenotes y haciendas. La carretera a Progreso es amplia y está en buen estado.

## Opción C: taxi o app de transporte
Puedes tomar un taxi autorizado del aeropuerto o pedir un auto por aplicación. Confirma la tarifa antes de subir.

## Opción D: autobús desde Mérida
Desde el centro de Mérida salen autobuses frecuentes a Progreso. Es la opción más económica, aunque primero tienes que llegar del aeropuerto al centro.

## Consejos de locales
- Llega de día si puedes: el atardecer en el malecón de Progreso es el mejor recibimiento.
- Si vienes a hacer kitesurf, avísanos tus fechas: te decimos cuándo suele haber mejor viento.
- Trae protector solar biodegradable, sombrero y mucha agua; el sol de Yucatán es intenso todo el año."""

GUIDE_BODY_EN = """Progreso is Mérida's port town and the closest beach to Yucatán's capital. Getting here is easy: fly into Mérida and in less than an hour you'll be by the sea. Here are all your options.

## 1. Fly into Mérida International Airport (MID)
Mérida's airport is the gateway to Progreso. There are daily direct flights from Mexico City and connections from other cities in Mexico. If you're coming from the US or Canada, you may find seasonal direct flights or connect through Mexico City.
- Compare prices on flight search engines and check several airlines: fares vary a lot by date.
- The best fares usually come from booking early and avoiding Mexican holidays.
- If you're heading to the coast, there's no need to stay in Mérida: you can go straight to Progreso.

## 2. From the airport to Progreso
The airport sits south of Mérida and Progreso lies to the north, so the drive crosses the city on the ring road and then follows the Mérida–Progreso highway. Allow 45 to 60 minutes depending on traffic.

## Option A: private transfer (the most comfortable)
We wait for you at arrivals with a name sign, track your flight in case of delays and drive you straight to your beach house. Ideal for families, travelers with kite gear or late arrivals.

## Option B: rental car
Rental agencies are right at the airport. A good choice if you want to explore cenotes and haciendas on your own. The highway to Progreso is wide and well maintained.

## Option C: taxi or ride-hailing app
You can take an authorized airport taxi or book a ride through an app. Confirm the fare before you get in.

## Option D: bus from Mérida
Frequent buses run from downtown Mérida to Progreso. It's the cheapest option, though you'll first need to get from the airport to downtown.

## Local tips
- Arrive in daylight if you can: sunset on Progreso's boardwalk is the best welcome.
- Coming to kitesurf? Send us your dates and we'll tell you when the wind is usually best.
- Bring reef-safe sunscreen, a hat and plenty of water; the Yucatán sun is strong year-round."""

GUIDE_FAQS = [
    (("¿Cuánto tiempo se hace del aeropuerto de Mérida a Progreso?", "How long is the drive from Mérida airport to Progreso?"),
     ("Entre 45 y 60 minutos en auto, según el tráfico al cruzar Mérida.", "Between 45 and 60 minutes by car, depending on traffic across Mérida.")),
    (("¿Hay aeropuerto en Progreso?", "Is there an airport in Progreso?"),
     ("No. El aeropuerto más cercano es el Aeropuerto Internacional de Mérida (MID).", "No. The closest airport is Mérida International Airport (MID).")),
    (("¿Qué pasa si mi vuelo se retrasa y reservé traslado?", "What if my flight is delayed and I booked a transfer?"),
     ("Monitoreamos tu vuelo y ajustamos la hora de recogida sin costo adicional.", "We track your flight and adjust the pickup time at no extra cost.")),
    (("¿Puedo ir a Progreso sin auto?", "Can I get to Progreso without a car?"),
     ("Sí. Puedes reservar un traslado privado, tomar taxi o app, o ir en autobús desde el centro de Mérida.", "Yes. You can book a private transfer, take a taxi or ride-hailing app, or catch a bus from downtown Mérida.")),
]

PACKAGES = [
    dict(slug="fin-de-semana-aqua-brava", order=1,
         experiences=["traslado-aeropuerto-merida-progreso", "casa-frente-al-mar", "kitesurf-iniciacion", "yate-atardecer"],
         title=("Fin de semana Aqua Brava", "Aqua Brava Weekend"),
         subtitle=("Lo mejor de la costa en tres días", "The best of the coast in three days"),
         summary=("Casa frente al mar, tu primera clase de kitesurf y un atardecer a bordo de un yate privado. Nosotros te recogemos en el aeropuerto y nos encargamos de todo lo demás.",
                  "A beachfront house, your first kitesurfing lesson and a sunset aboard a private yacht. We pick you up at the airport and take care of everything else."),
         description=("El paquete ideal para conocer Progreso: mar, viento y buena vida en un fin de semana sin preocupaciones. Ajustamos horarios a tu vuelo y al viento del día.",
                      "The perfect introduction to Progreso: sea, wind and good living in a carefree weekend. We adapt the schedule to your flight and the day's wind."),
         includes=("Traslado aeropuerto – casa – aeropuerto\n2 noches en casa frente al mar\nClase privada de kitesurf\nYate privado al atardecer\nConcierge durante tu estancia",
                   "Airport – house – airport transfer\n2 nights in a beachfront house\nPrivate kitesurfing lesson\nPrivate sunset yacht\nConcierge throughout your stay"),
         duration=("3 días / 2 noches", "3 days / 2 nights"), capacity=("Hasta 8 personas", "Up to 8 guests"),
         days=[
             (("Llegada al mar", "Arrival by the sea"),
              ("Te recogemos en el aeropuerto de Mérida y te llevamos a tu casa frente al mar. Tarde libre en la playa y cena recomendada en el malecón.",
               "We pick you up at Mérida airport and take you to your beachfront house. Free afternoon on the beach and a recommended dinner on the boardwalk.")),
             (("Viento y golden hour", "Wind and golden hour"),
              ("Por la mañana, clase privada de kitesurf. Por la tarde zarpamos en yate privado para ver el atardecer sobre el Golfo.",
               "Private kitesurfing lesson in the morning. In the afternoon we set sail on a private yacht to watch the sunset over the Gulf.")),
             (("Despedida", "Farewell"),
              ("Mañana tranquila en la playa y traslado al aeropuerto a la hora de tu vuelo.",
               "A slow morning on the beach and a transfer to the airport in time for your flight.")),
         ]),
    dict(slug="escapada-en-pareja", order=2,
         experiences=["traslado-aeropuerto-merida-progreso", "casa-frente-al-mar", "yate-atardecer", "tour-cenotes-hacienda"],
         title=("Escapada en pareja", "Couples escape"),
         subtitle=("Mar, cenotes y atardeceres para dos", "Sea, cenotes and sunsets for two"),
         summary=("Cuatro días para desconectarse: casa frente al mar, yate privado al atardecer y un día en cenotes secretos con comida en hacienda.",
                  "Four days to unplug: a beachfront house, a private sunset yacht and a day at hidden cenotes with lunch at a hacienda."),
         description=("Pensado para aniversarios, lunas de miel o simplemente para darse un respiro. Podemos agregar detalles como cena privada, decoración o fotógrafo.",
                      "Designed for anniversaries, honeymoons or simply taking a breather. We can add touches like a private dinner, decorations or a photographer."),
         includes=("Traslados privados\n3 noches frente al mar\nYate privado al atardecer\nTour de cenotes y hacienda\nDetalle de bienvenida",
                   "Private transfers\n3 nights by the sea\nPrivate sunset yacht\nCenotes and hacienda tour\nWelcome gift"),
         duration=("4 días / 3 noches", "4 days / 3 nights"), capacity=("2 personas", "2 guests"),
         days=[
             (("Bienvenida", "Welcome"), ("Traslado privado desde el aeropuerto y llegada a la casa. Detalle de bienvenida y tarde libre.",
                                          "Private transfer from the airport and arrival at the house. Welcome gift and a free afternoon.")),
             (("Yucatán profundo", "Heart of Yucatán"), ("Día de cenotes poco visitados y comida yucateca en una hacienda restaurada.",
                                                          "A day of hidden cenotes and Yucatecan lunch at a restored hacienda.")),
             (("Atardecer en el Golfo", "Sunset on the Gulf"), ("Mañana libre en la playa y por la tarde, yate privado con bebidas y botanas gourmet.",
                                                                 "Free morning on the beach, then a private yacht with drinks and gourmet bites in the afternoon.")),
             (("Regreso", "Departure"), ("Desayuno sin prisa y traslado al aeropuerto.", "An unhurried breakfast and transfer to the airport.")),
         ]),
    dict(slug="semana-de-kitesurf", order=3,
         experiences=["traslado-aeropuerto-merida-progreso", "casa-frente-al-mar", "kitesurf-iniciacion", "kitesurf-downwinder"],
         title=("Semana de kitesurf", "Kitesurf week"),
         subtitle=("De tus primeros vuelos a navegar solo", "From your first flights to riding on your own"),
         summary=("Una semana entera para aprender o mejorar tu kitesurf con clases diarias, hospedaje frente al spot y un downwinder para cerrar.",
                  "A full week to learn or level up your kitesurfing with daily lessons, accommodation by the spot and a downwinder to finish."),
         description=("Programamos las clases según el pronóstico de viento para aprovechar cada día. Ideal para principiantes que quieren salir navegando y para riders que buscan progresar.",
                      "We schedule lessons around the wind forecast to make the most of every day. Ideal for beginners who want to ride independently and riders looking to progress."),
         includes=("Traslados aeropuerto\n6 noches frente al mar\nClases privadas de kitesurf\nEquipo completo\nDownwinder con lancha de apoyo\nFotos y video de tu progreso",
                   "Airport transfers\n6 nights by the sea\nPrivate kitesurfing lessons\nFull gear\nDownwinder with support boat\nPhotos and video of your progress"),
         duration=("7 días / 6 noches", "7 days / 6 nights"), capacity=("1–4 riders", "1–4 riders"),
         days=[
             (("Llegada y evaluación", "Arrival and assessment"), ("Traslado desde el aeropuerto, instalación y charla de seguridad y nivel con tu instructor.",
                                                                  "Airport transfer, check-in and a safety and level briefing with your instructor.")),
             (2, ("Clases según el viento", "Lessons with the wind"), ("Del día 2 al 5: sesiones diarias de kitesurf según el viento: control de cometa, waterstart y primeros bordes. Tardes libres para descansar o explorar.",
                                                           "Daily kitesurfing sessions based on the wind: kite control, waterstart and first tacks. Free afternoons to rest or explore.")),
             (6, ("Downwinder", "Downwinder"), ("Cierre de la semana con una travesía a favor del viento acompañados por lancha de apoyo.",
                                             "Close out the week with a downwind journey escorted by a support boat.")),
             (7, ("Regreso", "Departure"), ("Traslado al aeropuerto con tus fotos y videos de la semana.", "Transfer to the airport with your photos and videos from the week.")),
         ]),
]


def tr(obj_kwargs, field, pair):
    obj_kwargs[f"{field}_es"], obj_kwargs[f"{field}_en"] = pair


class Command(BaseCommand):
    help = "Crea categorías, experiencias y guías de ejemplo en español e inglés (no duplica)."

    def handle(self, *args, **opts):
        cats = {}
        for i, (slug, icon, name, tagline) in enumerate(CATEGORIES):
            d = {"icon": icon, "order": i}
            tr(d, "name", name)
            tr(d, "tagline", tagline)
            cats[slug], _ = Category.objects.update_or_create(slug=slug, defaults=d)

        exps = {}
        for e in EXPERIENCES:
            e = dict(e)
            slug = e.pop("slug")
            d = {"category": cats[e.pop("cat")], "is_featured": e.pop("featured", False), "order": e.pop("order")}
            tr(d, "location", e.pop("location", ("Progreso, Yucatán", "Progreso, Yucatán")))
            tr(d, "price_unit", ("por persona", "per person"))
            for field, pair in e.items():
                tr(d, field, pair)
            exps[slug], _ = Experience.objects.update_or_create(slug=slug, defaults=d)

        g = {"reading_minutes": 5, "is_featured": True, "is_published": True}
        tr(g, "title", ("Cómo llegar a Progreso, Yucatán", "How to get to Progreso, Yucatán"))
        tr(g, "excerpt", ("Vuelos a Mérida, cuánto se hace del aeropuerto a la playa y todas las formas de llegar: traslado privado, auto, taxi o autobús.",
                          "Flights to Mérida, how long it takes from the airport to the beach and every way to get here: private transfer, car, taxi or bus."))
        tr(g, "body", (GUIDE_BODY_ES, GUIDE_BODY_EN))
        tr(g, "seo_title", ("Cómo llegar a Progreso desde Mérida y el aeropuerto", "How to get to Progreso from Mérida airport"))
        tr(g, "seo_description", ("Guía para llegar a Progreso, Yucatán: vuelos a Mérida, tiempo de traslado desde el aeropuerto y opciones de transporte.",
                                  "Guide to reaching Progreso, Yucatán: flights to Mérida, airport transfer times and every transport option."))
        guide, _ = Guide.objects.update_or_create(slug="como-llegar-a-progreso", defaults=g)
        guide.related_experiences.set([exps["traslado-aeropuerto-merida-progreso"], exps["casa-frente-al-mar"], exps["yate-atardecer"]])
        guide.faqs.all().delete()
        for i, (q, a) in enumerate(GUIDE_FAQS):
            f = {"guide": guide, "order": i}
            tr(f, "question", q)
            tr(f, "answer", a)
            GuideFAQ.objects.create(**f)

        for pk in PACKAGES:
            pk = dict(pk)
            slug, days, exp_slugs = pk.pop("slug"), pk.pop("days"), pk.pop("experiences")
            d = {"order": pk.pop("order"), "is_featured": True}
            for field, pair in pk.items():
                tr(d, field, pair)
            package, _ = Package.objects.update_or_create(slug=slug, defaults=d)
            package.experiences.set([exps[x] for x in exp_slugs])
            package.days.all().delete()
            for n, entry in enumerate(days, start=1):
                if len(entry) == 3:  # (número de día, título, descripción)
                    n, title, desc = entry
                else:
                    title, desc = entry
                day = {"package": package, "day": n}
                tr(day, "title", title)
                tr(day, "description", desc)
                PackageDay.objects.create(**day)

        self.stdout.write(self.style.SUCCESS(
            f"Listo: {Category.objects.count()} categorías, {Experience.objects.count()} experiencias, "
            f"{Package.objects.count()} paquetes, {Guide.objects.count()} guías."
        ))
