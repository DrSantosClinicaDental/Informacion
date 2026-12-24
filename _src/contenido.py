# -*- coding: utf-8 -*-
"""Textos y datos del sitio clinicadentaldrsantos.com.

REGLA DEL DOCTOR: no inventar ni un mínimo detalle. Todo lo de aquí sale de datos
confirmados (sitio anterior, Google Business, publicaciones aprobadas, reseñas reales
de Google). Si cambia un precio u horario, cámbialo aquí y vuelve a ejecutar build.py."""
from urllib.parse import quote
from servicios_es import SERVICES_ES
from servicios_en import SERVICES_EN

BASE = "https://clinicadentaldrsantos.com"
WA_NUM = "526147804673"
MAPS = "https://maps.google.com/maps?cid=6005174404874518300"
FB = "https://www.facebook.com/p/Clinica-Dental-Dr-Santos-61583280543596/"
IG = "https://www.instagram.com/dr.sebastiansantos/"
DIRECTIONS = "https://www.google.com/maps/dir/?api=1&destination=Clinica%20Dental%20Dr.%20Santos&destination_place_id=ChIJd_9GH7FZ54YRHD_Q8E2qVlM"
MAP_EMBED = "https://maps.google.com/maps?q=31.7342347,-106.440706&z=16&output=embed"
REVIEW_URL = "https://search.google.com/local/writereview?placeid=ChIJd_9GH7FZ54YRHD_Q8E2qVlM"
VERSION = "20261223"
TODAY = "2026-12-22"

def wa_link(text):
    return f"https://wa.me/{WA_NUM}?text={quote(text)}"

# ------------------------------------------------------------------ textos comunes
UI = {
 "es": dict(
  home="Inicio", home_path="/",
  nav=[("/#tratamientos", "Tratamientos"), ("/pacientes-de-el-paso/", "Desde El Paso"), ("/#opiniones", "Opiniones"), ("/#ubicacion", "Ubicación")],
  switch="English",
  closure="Vacaciones de fin de año: cerramos del 24 de diciembre al 2 de enero y regresamos el 3 de enero. Agenda a más tardar el 23 o aparta desde ya tu cita para enero.",
  wa_default="Hola, quiero agendar una valoración.",
  book="Agendar por WhatsApp", book_short="Agendar", call="Llamar", book_online="Agenda tu cita en línea",
  reassure="Eliges día y hora en menos de un minuto · Solo con cita previa",
  directions="Cómo llegar", directions_long="Abrir en Google Maps",
  quick="Acciones rápidas", menu="Menú principal", skip="Saltar al contenido",
  brand="Clínica Dental Dr. Santos",
  foot_about="Atención dental en Ciudad Juárez con el Dr. Sebastián Roberto Santos Sánchez, Cirujano Dentista egresado de la UACJ. Valoración y plan con costos antes de cualquier tratamiento.",
  foot_links=[("/implantes", "Implantes"), ("/coronas-de-zirconia/", "Coronas de zirconia"), ("/brackets-y-alineadores/", "Brackets y alineadores"), ("/carillas", "Carillas"), ("/blanqueamiento", "Blanqueamiento"),
              ("/endodoncia/", "Endodoncia"), ("/extraccion-muelas-del-juicio/", "Muelas del juicio"), ("/limpieza-dental/", "Limpieza dental"),
              ("/pacientes-de-el-paso/", "Pacientes de El Paso"), ("/Preguntas", "Preguntas frecuentes"), ("/agenda", "Agenda tu cita")],
  visit="Visítanos",
  landmark="Entre Paseo Triunfo de la República y Av. Vicente Guerrero, a pocos metros de Walmart Monumental.",
  hours_short="Lunes a sábado 8:00–19:00 · Domingo 10:00–17:00 · Solo con cita",
  more="Tratamientos y más",
  legal="© 2026 Clínica Dental Dr. Santos · Cirujano Dentista, Céd. Prof. 15499482 (UACJ)",
  privacy="Aviso de privacidad", google_review="reseña en Google",
  days_ws="Lunes a sábado", h_ws="8:00 a. m. – 7:00 p. m.", day_sun="Domingo", h_sun="10:00 a. m. – 5:00 p. m.",
  visit_kicker="Ubicación y horario", visit_title="A minutos del Puente Córdova de las Américas",
  visit_sub="Estamos sobre la Av. Plutarco Elías Calles, en la colonia El Colegio. Atendemos solo con cita previa.",
  hours="Horario", parking="Estacionamiento sobre la calle José Borunda, a unos pasos.",
  appt_only="Atención solo con cita previa. Escríbenos y te confirmamos tu horario por WhatsApp.",
  map_title="Mapa de la Clínica Dental Dr. Santos", faq_title="Preguntas frecuentes",
  cta_title="Da el primer paso hoy", cta_text="Elige el día y la hora que mejor te queden. ¿Tienes dudas? Escríbenos por WhatsApp.",
  rating="4.8 en Google · 19 reseñas",
  cred_doc="Céd. Prof. 15499482 · UACJ", cred_bridge="Te recogemos en el puente si vienes de El Paso", cred_pay="Efectivo, tarjeta o transferencia",
  plan_alt="Ejemplo de un plan de tratamiento con prioridades", plan_title="Tu plan de tratamiento", plan_sample="Ejemplo",
  plan_sum="Conoces el costo antes de empezar", plan_note="Ejemplo ilustrativo. Tu plan depende de tu valoración.",
  see_more="Ver detalles", read_reviews="Leer todas en Google",
  route_alt="Mapa: cruzas por el Puente Córdova de las Américas y te llevamos a la clínica", clinic="Clínica",
  disclaimer="Contenido informativo; no sustituye una valoración dental.",
  first_visit="Tu primera visita",
  first_visit_text="En enero de 2027, tu valoración con Diagnóstico 360 cuesta $450 MXN e incluye consulta, radiografías y limpieza. Sales con un diagnóstico claro y un plan con costos antes de empezar cualquier tratamiento.",
  also="También te puede interesar"),
 "en": dict(
  home="Home", home_path="/en/",
  nav=[("/en/#tratamientos", "Treatments"), ("/en/el-paso-to-juarez/", "From El Paso"), ("/en/#opiniones", "Reviews"), ("/en/#ubicacion", "Location")],
  switch="Español",
  closure="Holiday break: we're closed December 24 through January 2 and reopen January 3. Book by December 23 on WhatsApp.",
  wa_default="Hi! I'd like to book an evaluation.",
  book="Book on WhatsApp", book_short="Book", call="Call",
  reassure="Book in a minute on WhatsApp · By appointment only",
  directions="Directions", directions_long="Open in Google Maps",
  quick="Quick actions", menu="Main menu", skip="Skip to content",
  brand="Dr. Santos Dental Clinic",
  foot_about="Dental care in Ciudad Juárez with Dr. Sebastián Roberto Santos Sánchez, a UACJ-trained dental surgeon. Evaluation and a clear plan with costs before any treatment.",
  foot_links=[("/en/dental-implants/", "Dental implants"), ("/en/zirconia-crowns/", "Zirconia crowns"), ("/en/braces-and-aligners/", "Braces and aligners"), ("/en/veneers/", "Veneers"),
              ("/en/teeth-whitening/", "Teeth whitening"), ("/en/root-canal/", "Root canal"), ("/en/el-paso-to-juarez/", "Visiting from El Paso"), ("/", "Sitio en español")],
  visit="Visit us",
  landmark="Between Paseo Triunfo de la República and Av. Vicente Guerrero, a few meters from Walmart Monumental.",
  hours_short="Mon–Sat 8 am–7 pm · Sun 10 am–5 pm · By appointment",
  more="Treatments",
  legal="© 2026 Dr. Santos Dental Clinic · Dental Surgeon, Prof. License 15499482 (UACJ)",
  privacy="Privacy notice (Spanish)", google_review="Google review",
  days_ws="Monday to Saturday", h_ws="8:00 am – 7:00 pm", day_sun="Sunday", h_sun="10:00 am – 5:00 pm",
  visit_kicker="Location & hours", visit_title="Minutes from the Bridge of the Americas",
  visit_sub="We're on Av. Plutarco Elías Calles in Ciudad Juárez. By appointment only.",
  hours="Hours", parking="Parking on José Borunda street, a few steps away.",
  appt_only="By appointment only. Message us and we'll confirm your time on WhatsApp.",
  map_title="Map of Dr. Santos Dental Clinic", faq_title="Frequently asked questions",
  cta_title="Take the first step today", cta_text="Message us on WhatsApp, tell us what's going on and we'll help you book your evaluation.",
  rating="4.8 on Google · 19 reviews",
  cred_doc="Prof. License 15499482 · UACJ", cred_bridge="Pickup at the Bridge of the Americas", cred_pay="Cash, card or bank transfer",
  plan_alt="Example of a treatment plan with priorities", plan_title="Your treatment plan", plan_sample="Example",
  plan_sum="You know the cost before we start", plan_note="Illustrative example. Your plan depends on your evaluation.",
  see_more="See details", read_reviews="Read them all on Google",
  route_alt="Map: cross the Bridge of the Americas and we drive you to the clinic", clinic="Clinic",
  disclaimer="Information only; it doesn't replace a dental evaluation.",
  first_visit="Your first visit",
  first_visit_text="In January 2027, your evaluation with Diagnóstico 360 is $450 MXN and includes the check-up, X-rays and a cleaning. You leave with a clear diagnosis and a plan with costs before any treatment.",
  also="You may also like"),
}

PHOTOS = [
 ("consultorio.webp", {"es": "Consultorio de la Clínica Dental Dr. Santos", "en": "Treatment room at Dr. Santos Dental Clinic"}),
 ("sala-de-espera.webp", {"es": "Sala de espera con sillón y espejo", "en": "Waiting room with armchair and mirror"}),
 ("sala-de-espera-2.webp", {"es": "Sala de espera de la clínica", "en": "Clinic waiting room"}),
]

# Reseñas reales de Google (texto recortado, sin cambiar el sentido).
REVIEWS = {
 "rafael": dict(name="Rafael T.",
   es="Tiene mano muy ligera, no sentí ningún malestar, anestesia muy bien, hace las limpiezas excelente y tiene precios muy buenos.",
   es_short="Tiene mano muy ligera, no sentí ningún malestar… y tiene precios muy buenos.",
   en="He has a very gentle touch. I didn't feel any discomfort, the anesthesia was very good, his cleanings are excellent and his prices are very good."),
 "jaqueline": dict(name="Jaqueline C.",
   es="El doctor Sebastián y la doctora Martha son súper empáticos; en todo momento de la extracción me preguntaban si me encontraba bien y me explicaban los procedimientos. Y los precios que manejan son muy justos.",
   en="Dr. Sebastián and Dr. Martha are very empathetic. Throughout the extraction they kept asking if I was okay and explained each procedure. And their prices are very fair."),
 "annalise": dict(name="Annalise V.",
   es="Me realizó una extracción de las muelas del juicio y la verdad quedé muy satisfecha con la atención. Fue muy cuidadoso durante todo el procedimiento, estuvo pendiente de cómo me sentía y me explicó todo de manera clara.",
   en="He removed my wisdom teeth and I was very satisfied with the care. He was very careful throughout the procedure, kept checking how I felt and explained everything clearly."),
 "carolina": dict(name="Carolina C.",
   es="Nos explicaron cada procedimiento con mucha paciencia y nos hicieron sentir muy cómodos y seguros. Sin duda recomiendo este consultorio a cualquiera que busque un dentista honesto, cuidadoso y con gran calidad humana.",
   en="They explained every procedure very patiently and made us feel comfortable and safe. I recommend this office to anyone looking for an honest, careful and caring dentist."),
 "rubi": dict(name="Rubí C.",
   es="Buena atención y muy buena ubicación, queda muy cerca del puente.",
   en="Good care and a great location, very close to the bridge."),
 "luis": dict(name="Luis C.",
   es="Aquí he venido a hacerme limpiezas y a extracción de terceros molares. Muy buen trato y excelente explicación a todas mis dudas.",
   en="I've come here for cleanings and wisdom-tooth extraction. Very good care and excellent answers to all my questions."),
 "ale": dict(name="Ale B.",
   es="Me encantó la guarda que me hizo, además de que tiene muy buena mano y las limpiezas no me causan molestias. Precios muy accesibles.",
   en="I loved the night guard he made me. He has a gentle touch and cleanings don't bother me. Very affordable prices."),
 "butchart": dict(name="Rafael B.",
   es="Muy profesional el Dr. Santos, las instalaciones muy limpias y precios accesibles. Muy recomendable.",
   en="Dr. Santos is very professional, the office is very clean and prices are affordable. Highly recommended."),
 "xenua": dict(name="Xenua R.",
   es="Excelente servicio y personal, ¡quedé muy contenta!",
   en="Excellent service and staff, I was very happy!"),
}

# ------------------------------------------------------------------ inicio
HOME = {
 "es": dict(
  path="/", alt="/en/",
  title="Dentista en Ciudad Juárez | Clínica Dental Dr. Santos",
  desc="Dentista en Ciudad Juárez con 4.8 estrellas en Google. En enero, consulta, radiografías y limpieza por $450 MXN, con plan y costos antes de empezar. Implantes, coronas, brackets y más.",
  h1="Tu dentista en Ciudad Juárez, <em>cuidadoso y sin sorpresas en el precio</em>",
  lead="En enero, tu valoración con Diagnóstico 360 cuesta $450 MXN e incluye consulta, radiografías y limpieza. Te explicamos tus opciones con su costo antes de empezar. Tú decides con calma.",
  plan_items=[("Valoración con Diagnóstico 360", "Hoy · $450", True), ("Resina en una muela", "Prioridad", False),
              ("Limpieza dental", "Este mes", False), ("Blanqueamiento", "Opcional", False)],
  promo="Blanqueamiento sin lámpara ni calor a $2,400 MXN, solo hasta el 23 de diciembre.", promo_href="/blanqueamiento",
  need_kicker="¿Qué necesitas?", need_title="Empieza por lo que te pasa",
  need_sub="Elige tu caso y te explicamos el tratamiento, cómo es el proceso y qué esperar.",
  tiles=[
   ("pain", "Me duele un diente", "Dolor, sensibilidad o encía inflamada: agenda el primer espacio.", "Pedir cita", "/agenda"),
   ("implant", "Me falta un diente", "Implantes para volver a masticar y sonreír con seguridad.", "Implantes", "/implantes"),
   ("crown", "Tengo un diente roto", "Coronas de zirconia, sin metal y del tono de tus dientes.", "Coronas", "/coronas-de-zirconia/"),
   ("wisdom", "Muelas del juicio", "Extracción con anestesia local y explicación de cada paso.", "Extracción", "/extraccion-muelas-del-juicio/"),
   ("clean", "Limpieza dental", "Quita el sarro y evita tratamientos más caros.", "Limpieza", "/limpieza-dental/"),
   ("spark", "Quiero dientes más blancos", "Blanqueamiento en consultorio sin lámpara ni calor.", "Blanqueamiento", "/blanqueamiento"),
  ],
  need_more='También: <a href="/carillas">carillas</a>, <a href="/endodoncia/">endodoncia</a>, resinas, <a href="/brackets-y-alineadores/">brackets y alineadores</a> y guardas oclusales.',
  visit1_kicker="Tu primera visita", visit1_title="Así de sencillo es empezar",
  visit1_sub="Primero entiendes qué tienes y cuánto cuesta; después decides.",
  steps=[("Agenda en línea", "Elige el día y la hora que te queden mejor. Toma menos de un minuto.", ""),
         ("Valoración con Diagnóstico 360", "En enero incluye consulta, radiografías y limpieza, con un diagnóstico claro de lo que necesitas.", "$450 MXN"),
         ("Tu plan con costos", "Te explicamos tus opciones, qué es urgente y qué puede esperar, y el precio de cada tratamiento.", "")],
  ladder_kicker="Prevención", ladder_title="Atender a tiempo cuesta menos",
  ladder_sub="En odontología, que no duela no significa que esté bien. Así crece un problema cuando se deja pasar:",
  ladder=[("Limpieza", "Previene sarro e inflamación.", 22), ("Resina", "Detiene la caries antes de que avance.", 42),
          ("Endodoncia + corona", "Cuando la infección ya llegó al nervio.", 72), ("Extracción + implante", "Cuando el diente ya no se puede salvar.", 100)],
  ladder_note="Las barras muestran cómo crecen la complejidad y el costo; no son precios.",
  rev_kicker="Opiniones reales", rev_title="Lo que dicen nuestros pacientes",
  rev_score="Calificación promedio de 19 reseñas en Google",
  doc_kicker="Quién te atiende", doc_title="Te explica todo antes de empezar",
  doc_text="El Dr. Sebastián Roberto Santos Sánchez es Cirujano Dentista egresado de la Universidad Autónoma de Ciudad Juárez (UACJ). Puedes verificar su cédula profesional en el registro de la SEP. Su forma de trabajar: revisar con calma, explicarte tus opciones y cuidar que te sientas bien durante el tratamiento.",
  doc_name="Dr. Sebastián Roberto Santos Sánchez", doc_role="Cirujano Dentista",
  doc_uni_l="Universidad", doc_uni="UACJ", doc_ced_l="Cédula profesional", doc_verify="verificar en la SEP",
  ep_kicker="¿Vives en El Paso?", ep_title="Te recogemos en el Puente Córdova de las Américas",
  ep_ticks=["Agenda por WhatsApp y avísanos que vienes de El Paso.", "Cruza por el Puente Córdova de las Américas.",
            "Te recogemos y te llevamos a tu cita.", "Trae el documento con el que regresas a EE. UU."],
  ep_wa="Hola, vengo de El Paso. ¿Me ayudan a agendar y a coordinar el traslado desde el puente?",
  ep_btn="Pedir cita y traslado", ep_href="/pacientes-de-el-paso/", ep_more="Cómo funciona →",
  faq=[
   ("¿Cuánto cuesta la primera consulta?", "En enero de 2027, la valoración con Diagnóstico 360 cuesta $450 MXN. Incluye consulta, radiografías y limpieza, un diagnóstico claro y la explicación de tu plan con costos."),
   ("¿Atienden sin cita?", "Atendemos solo con cita previa. Te confirmamos la cita por WhatsApp; si no te llega la confirmación, escríbenos antes de salir para asegurarnos de que te estamos esperando."),
   ("Tengo dolor, ¿me pueden atender pronto?", "Escríbenos por WhatsApp o llámanos en cuanto puedas y cuéntanos qué sientes; buscamos el primer espacio disponible. Si la situación pone en riesgo tu vida, como una inflamación que dificulta respirar o tragar, acude al hospital más cercano."),
   ("¿Qué formas de pago aceptan?", "Efectivo, tarjetas y transferencias bancarias."),
   ("¿Tienen opciones para mi presupuesto?", "Sí. Contamos con diferentes opciones de tratamiento para que elijas la que mejor se adapte a tu bolsillo sin sacrificar calidad. También manejamos planes de pago; pregúntanos en tu valoración."),
   ("¿Aceptan seguros dentales de EE. UU.?", "No hacemos asignación directa a aseguradoras, pero te damos la documentación para que solicites tu reembolso si tu póliza lo permite."),
   ("¿Dónde están?", "En Av. Plutarco Elías Calles 315 Sur, Col. El Colegio, entre Paseo Triunfo de la República y Av. Vicente Guerrero, a pocos metros de Walmart Monumental. Hay estacionamiento sobre la calle José Borunda."),
  ]),
 "en": dict(
  path="/en/", alt="/",
  title="Dentist in Ciudad Juárez near El Paso | Dr. Santos Dental Clinic",
  desc="Dentist in Ciudad Juárez, minutes from the Bridge of the Americas. Rated 4.8 on Google. In January: check-up, X-rays and cleaning for $450 MXN, with a plan and costs before treatment.",
  h1="Your dentist in Juárez, <em>minutes from El Paso</em>",
  lead="In January, your evaluation with Diagnóstico 360 is $450 MXN and includes the check-up, X-rays and a cleaning. We explain your options and what each one costs before any treatment, so you can decide calmly.",
  plan_items=[("Evaluation with Diagnóstico 360", "Today · $450", True), ("Filling on a molar", "Priority", False),
              ("Dental cleaning", "This month", False), ("Teeth whitening", "Optional", False)],
  promo="Teeth whitening without lamps or heat: $2,400 MXN through December 23.", promo_href="/en/teeth-whitening/",
  need_kicker="What do you need?", need_title="Start with what's going on",
  need_sub="Pick your situation and we'll explain the treatment, the process and what to expect.",
  tiles=[
   ("pain", "I have a toothache", "Pain that won't go away, sensitivity or swollen gums. Message us and we'll find the first opening.", "Book now", wa_link("Hi! I have a toothache and I'd like an appointment as soon as possible.")),
   ("implant", "I'm missing a tooth", "Dental implants to chew and smile with confidence again.", "Implants", "/en/dental-implants/"),
   ("crown", "I have a broken tooth", "Metal-free zirconia crowns that match your teeth.", "Crowns", "/en/zirconia-crowns/"),
   ("pain", "I may need a root canal", "Save a tooth with an infected nerve instead of pulling it.", "Root canal", "/en/root-canal/"),
   ("spark", "I want whiter teeth", "In-office whitening without lamps or heat.", "Whitening", "/en/teeth-whitening/"),
   ("smile", "I want a better smile", "Porcelain or resin veneers for color and shape.", "Veneers", "/en/veneers/"),
  ],
  need_more="We also do cleanings, fillings, wisdom-tooth extractions, <a href=\"/en/braces-and-aligners/\">braces and aligners</a> and night guards.",
  visit1_kicker="Your first visit", visit1_title="Getting started is simple",
  visit1_sub="First you understand what you have and what it costs; then you decide.",
  steps=[("Message us on WhatsApp", "Tell us what's going on and pick a day and time. We confirm your appointment on WhatsApp.", ""),
         ("Evaluation with Diagnóstico 360", "In January it includes the check-up, X-rays and a cleaning, with a clear diagnosis of what you need.", "$450 MXN"),
         ("Your plan with costs", "We explain your options, what's urgent and what can wait, and the price of each treatment.", "")],
  ladder_kicker="Prevention", ladder_title="Treating problems early costs less",
  ladder_sub="In dentistry, no pain doesn't mean no problem. This is how a problem grows when it's left alone:",
  ladder=[("Cleaning", "Prevents tartar and inflammation.", 22), ("Filling", "Stops a cavity before it goes deeper.", 42),
          ("Root canal + crown", "When the infection has reached the nerve.", 72), ("Extraction + implant", "When the tooth can't be saved.", 100)],
  ladder_note="The bars show how complexity and cost grow; they are not prices.",
  rev_kicker="Real reviews", rev_title="What our patients say",
  rev_score="Average rating from 19 Google reviews",
  doc_kicker="Who treats you", doc_title="He explains everything before we start",
  doc_text="Dr. Sebastián Roberto Santos Sánchez is a dental surgeon who graduated from the Universidad Autónoma de Ciudad Juárez (UACJ). You can verify his professional license in Mexico's SEP registry. His approach: take his time, explain your options and make sure you feel comfortable during treatment.",
  doc_name="Dr. Sebastián Roberto Santos Sánchez", doc_role="Dental surgeon",
  doc_uni_l="University", doc_uni="UACJ", doc_ced_l="Professional license", doc_verify="verify at SEP",
  ep_kicker="Coming from El Paso?", ep_title="We pick you up at the Bridge of the Americas",
  ep_ticks=["Book on WhatsApp and tell us you're coming from El Paso.", "Cross the Bridge of the Americas (Córdova).",
            "We pick you up and drive you to your appointment.", "Bring the travel document you use to re-enter the US."],
  ep_wa="Hi! I'm coming from El Paso. Can you help me book and arrange the pickup at the bridge?",
  ep_btn="Request appointment & pickup", ep_href="/en/el-paso-to-juarez/", ep_more="How it works →",
  faq=[
   ("How much is the first visit?", "In January 2027, the evaluation with Diagnóstico 360 is $450 MXN. It includes the check-up, X-rays and a cleaning, a clear diagnosis and an explanation of your plan with costs."),
   ("How do I get from El Paso to the clinic?", "Cross the Bridge of the Americas (Córdova) and we pick you up there. Ask for the pickup when you book on WhatsApp."),
   ("Do you take walk-ins?", "We see patients by appointment only. We confirm your appointment on WhatsApp; if you don't get the confirmation, message us before you leave."),
   ("What payment methods do you accept?", "Cash, cards and bank transfers."),
   ("Can I use my US dental insurance?", "We don't bill insurers directly, but we give you the paperwork to file for reimbursement if your plan allows it."),
   ("Do you speak English?", "Yes, we can explain your diagnosis and plan in English or Spanish."),
  ]),
}

RELATED = {
 "es": [("/implantes", "Implantes"), ("/coronas-de-zirconia/", "Coronas de zirconia"), ("/brackets-y-alineadores/", "Brackets y alineadores"), ("/carillas", "Carillas"), ("/blanqueamiento", "Blanqueamiento"),
        ("/endodoncia/", "Endodoncia"), ("/extraccion-muelas-del-juicio/", "Muelas del juicio"), ("/limpieza-dental/", "Limpieza dental"), ("/pacientes-de-el-paso/", "Pacientes de El Paso")],
 "en": [("/en/dental-implants/", "Dental implants"), ("/en/zirconia-crowns/", "Zirconia crowns"), ("/en/braces-and-aligners/", "Braces and aligners"), ("/en/veneers/", "Veneers"),
        ("/en/teeth-whitening/", "Teeth whitening"), ("/en/root-canal/", "Root canal"), ("/en/el-paso-to-juarez/", "Visiting from El Paso")],
}

SERVICES = {"es": SERVICES_ES, "en": SERVICES_EN}

# ------------------------------------------------------------------ agenda
AGENDA = dict(
 title="Agenda tu cita | Clínica Dental Dr. Santos, Ciudad Juárez",
 desc="Agenda en línea: elige día y hora en menos de un minuto. En enero, consulta, radiografías y limpieza por $450 MXN. Atención solo con cita previa en Ciudad Juárez.",
 trust=["★★★★★ 4.8 en Google · 19 reseñas", "Cirujano Dentista UACJ · Céd. 15499482", "En enero: consulta, radiografías y limpieza $450 MXN"],
 h1="Agenda tu cita",
 intro="Elige el día y la hora que mejor te queden. Toma menos de un minuto y tu cita queda en nuestra agenda.",
 wa_alt="¿Prefieres que te ayudemos? Escríbenos por WhatsApp y te proponemos día y hora.",
 wa_title="Por WhatsApp (recomendado)",
 wa_text="Cuéntanos qué necesitas y te proponemos día y hora. Si vienes de El Paso, avísanos para coordinar tu traslado desde el puente.",
 form_title="O déjanos tus datos",
 form_text="Te contactamos por WhatsApp o llamada para confirmar tu cita.",
 motivos=["Valoración / revisión general", "Tengo dolor (urgencia)", "Limpieza dental", "Extracción / muelas del juicio", "Resinas",
          "Endodoncia", "Coronas", "Implantes", "Carillas", "Blanqueamiento", "Brackets / ortodoncia", "Guarda oclusal", "Otro"],
)

PROXIMA = dict(
 title="Agenda tu próxima cita | Clínica Dental Dr. Santos",
 desc="Pacientes de la Clínica Dental Dr. Santos: agenden su próxima cita (limpieza, revisión o continuación de tratamiento).",
 h1="Agenda tu próxima cita",
 intro="Elige la cita que te indicó el doctor y el día que se te facilite. Te tomará menos de un minuto.",
)

# ------------------------------------------------------------------ preguntas frecuentes
PREGUNTAS = dict(
 title="Preguntas Frecuentes | Clínica Dental Dr. Santos, Ciudad Juárez",
 desc="Costos de la primera visita, formas de pago, seguros de EE. UU., urgencias, blanqueamiento, implantes, carillas y visitas desde El Paso.",
 intro="Respuestas claras a lo que más nos preguntan. Si tienes otra duda, escríbenos por WhatsApp.",
 groups=[
  ("Primera visita y costos", [
   ("¿Qué debo esperar en mi primera visita?", "Hacemos un examen dental completo, que puede incluir radiografías digitales. Revisamos tu historial médico y dental y lo que te preocupa o quieres mejorar. Después te explicamos tu plan de tratamiento con costos y resolvemos tus dudas."),
   ("¿Cuánto cuesta la valoración?", "En enero de 2027, la valoración con Diagnóstico 360 cuesta $450 MXN e incluye consulta, radiografías y limpieza."),
   ("¿Manejan brackets y alineadores?", "Sí. En tu valoración revisamos tu mordida y te decimos cuál opción le conviene a tu caso, con su costo antes de empezar."),
   ("¿Tienen opciones para mi presupuesto?", "Sí. Te explicamos las opciones de tratamiento y de materiales para que elijas la que mejor se adapte a tu bolsillo sin sacrificar calidad."),
   ("¿Atienden sin cita?", "Solo con cita previa. Te confirmamos por WhatsApp; si no recibes la confirmación, escríbenos antes de salir."),
  ]),
  ("Pagos y seguros", [
   ("¿Qué formas de pago aceptan?", "Efectivo, tarjetas y transferencias bancarias."),
   ("¿Tienen planes de pago?", "Sí, manejamos planes de pago para que puedas cubrir tu tratamiento de forma espaciada. Pregúntanos en tu valoración."),
   ("¿Aceptan seguros dentales de EE. UU.?", "No hacemos asignación directa a aseguradoras, pero te damos la documentación para que solicites tu reembolso si tu póliza lo permite."),
  ]),
  ("Urgencias", [
   ("¿Qué hago si tengo una urgencia dental?", "Si tienes dolor agudo, una fractura o inflamación, escríbenos por WhatsApp o llámanos al 614 780 4673 y buscamos el primer espacio disponible. Si la situación pone en riesgo tu vida, acude al hospital más cercano."),
  ]),
  ("Tratamientos", [
   ("¿El blanqueamiento es seguro? ¿Daña los dientes?", "Hecho bajo supervisión profesional es seguro y no daña el esmalte. Algunas personas sienten sensibilidad temporal, que suele desaparecer en poco tiempo."),
   ("¿Cuánto duran los resultados del blanqueamiento?", "En promedio de 1 a 3 años, según tus hábitos. Evitar café, té, vino tinto, refrescos oscuros y tabaco ayuda a que duren más. También ofrecemos retoques."),
   ("¿Soy candidato para implantes?", "La mayoría de las personas con buena salud general y suficiente hueso lo son. Se necesita una valoración con radiografías. La diabetes no controlada o fumar mucho pueden afectar el resultado."),
   ("¿Las carillas se ven naturales?", "Sí. Las carillas, sobre todo las de porcelana, imitan la translucidez y el brillo de los dientes naturales. Elegimos contigo el color y la forma."),
   ("¿Cómo sé si necesito una endodoncia?", "Solo una valoración con radiografías lo confirma. Escríbenos si tienes dolor que no se quita, dolor al morder, encía inflamada o un diente oscuro."),
  ]),
  ("Prevención y niños", [
   ("¿Cada cuánto debo ir al dentista?", "Por lo general cada seis meses, para una revisión y una limpieza profesional. Si tienes enfermedad de las encías o tiendes a hacer caries, te podemos recomendar visitas más frecuentes."),
   ("¿A qué edad debe ir mi hijo al dentista por primera vez?", "Alrededor de su primer cumpleaños o cuando le salga el primer diente. Así se familiariza con el consultorio, revisamos el desarrollo de sus dientes y te orientamos sobre su higiene."),
  ]),
  ("Pacientes de El Paso", [
   ("¿Cómo llego desde El Paso?", "Cruza por el Puente Córdova de las Américas y te recogemos ahí. Pide el traslado al agendar por WhatsApp."),
   ("¿Qué documentos necesito?", "Una identificación y el documento con el que regresas a EE. UU. (pasaporte, passport card o SENTRI)."),
  ]),
 ])

# ------------------------------------------------------------------ aviso de privacidad (sitio web)
AVISO = dict(
 intro="Este aviso explica qué datos recabamos a través de este sitio web y para qué los usamos.",
 fecha="22 de diciembre de 2026",
 secciones=[
  ("Responsable", "C.D. Sebastián Roberto Santos Sánchez (Clínica Dental Dr. Santos), con domicilio en Av. Plutarco Elías Calles 315 Sur, Col. El Colegio, C.P. 32340, Ciudad Juárez, Chihuahua, es responsable del tratamiento de los datos personales que nos proporcionas en este sitio. Contacto: <a href=\"mailto:sebastian.roberto.santos@gmail.com\">sebastian.roberto.santos@gmail.com</a> o 614 780 4673."),
  ("Datos que recabamos en el sitio", "Nombre, WhatsApp, correo (opcional), motivo de consulta, comentarios y el horario que eliges al agendar tu cita, así como los mensajes que nos envías por WhatsApp. En este sitio no te pedimos tu historial médico; esos datos se recaban en consulta, con su propio aviso de privacidad."),
  ("Para qué los usamos", "Para contactarte, agendar, confirmar o cambiar tu cita y responder tus dudas. No usamos tus datos para otros fines sin tu consentimiento."),
  ("Servicios de terceros", "Cuando agendas en línea, tu cita se guarda en el Google Calendar del consultorio (Google) y nos llega un aviso privado por Discord para confirmártela por WhatsApp. Si escribes tu correo, Google Calendar te envía la invitación de la cita. El sitio usa Google Analytics y la etiqueta de Google Ads para medir cuántas personas lo visitan y agendan; esa medición puede usar cookies y no incluye tu nombre ni tu teléfono. Puedes bloquear las cookies desde tu navegador. Además usamos Microsoft Clarity, que registra de forma anónima cómo se navega el sitio (clics y desplazamiento) para mejorarlo; el formulario de citas está oculto en esas grabaciones. El mapa se muestra con Google Maps."),
  ("Datos compartidos", "No vendemos ni cedemos tus datos. Solo se comunican a las autoridades cuando una ley lo exija."),
  ("Tus derechos", "Puedes solicitar el acceso, rectificación, cancelación u oposición al tratamiento de tus datos, o revocar tu consentimiento, por escrito en el domicilio del consultorio o al correo indicado, con tu nombre, el derecho que ejerces y un medio para responderte. Si consideras que tu derecho no fue atendido, puedes acudir a la Secretaría Anticorrupción y Buen Gobierno."),
  ("Cambios a este aviso", "Cualquier cambio se publicará en esta página."),
 ])

REDIRECTS = {"/Agendar.html": "/agenda", "/faq-detallada.html": "/Preguntas"}
