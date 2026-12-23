# -*- coding: utf-8 -*-
"""Treatment pages in English. Confirmed facts only."""

EVAL = ("$450 MXN", "Your evaluation in January 2027", None, "Includes check-up, X-rays and a cleaning, with your plan and costs before treatment")

SERVICES_EN = [
dict(path="/en/dental-implants/", alt="/implantes", crumb="Dental implants",
 title="Dental Implants in Juárez near El Paso | Dr. Santos Dental Clinic",
 desc="Replace missing teeth with dental implants in Ciudad Juárez, minutes from El Paso. X-rays and evaluation first, a plan with costs, and pickup at the bridge.",
 h1="Dental implants in Juárez, minutes from El Paso",
 intro="A dental implant replaces a missing tooth from the root up, so you can chew and smile with confidence again. We evaluate your case first and give you a clear plan with costs before anything starts.",
 wa="Hi! I'd like information about dental implants.",
 price=[EVAL], review="carolina",
 body="""
<h2>What a dental implant includes</h2>
<ul>
<li><strong>Implant:</strong> a titanium post that integrates with the bone and works as the new root.</li>
<li><strong>Abutment:</strong> the connector that joins the implant to the crown.</li>
<li><strong>Crown:</strong> the visible tooth, custom-made to match the shape and shade of your other teeth.</li>
</ul>
<p>Because it doesn't rely on the neighboring teeth, an implant replaces a tooth without grinding down healthy teeth next to it, and it helps preserve the jawbone where the tooth was lost.</p>
<h2>How the process works</h2>
<ol>
<li><strong>Evaluation:</strong> X-rays and a review of your general health to design a plan for your case. We use digital tools to plan the implant position.</li>
<li><strong>Placement:</strong> in a calm appointment with local anesthesia, we place the titanium post.</li>
<li><strong>Healing:</strong> the bone usually needs a few months to bond firmly with the implant.</li>
<li><strong>Final crown:</strong> once it's ready, we place your custom crown.</li>
</ol>
<p><strong>Coming from El Paso?</strong> Plan for at least two visits a few months apart. We schedule them around your trips and can pick you up at the Bridge of the Americas each time.</p>
<h2>Are you a candidate?</h2>
<p>Most adults in good general health with enough bone can be evaluated for an implant. Uncontrolled diabetes or heavy smoking can affect the result, so only an evaluation with X-rays can confirm it.</p>
""",
 faq=[("Does getting an implant hurt?", "The implant is placed under local anesthesia. We explain what to expect after the appointment and how to care for the area while it heals."),
      ("How many trips from El Paso will I need?", "Usually at least two: one to place the implant and another, a few months later, for the final crown. Your evaluation tells you the exact plan."),
      ("How much does an implant cost?", "It depends on your case: available bone, the type of crown and whether any additional procedure is needed. Your evaluation ($450 MXN in January, with X-rays and a cleaning) gives you the cost before treatment."),
      ("How long does an implant last?", "With good hygiene at home and regular check-ups, an implant is designed to last for many years.")]),

dict(path="/en/zirconia-crowns/", alt="/coronas-de-zirconia/", crumb="Zirconia crowns",
 title="Zirconia Crowns in Juárez near El Paso | Dr. Santos Dental Clinic",
 desc="Metal-free zirconia crowns in Ciudad Juárez, minutes from El Paso. Strong, natural-looking crowns for broken teeth, large fillings or after a root canal.",
 h1="Zirconia crowns in Juárez, near El Paso",
 intro="A crown covers and protects a tooth that is too damaged for a filling. Our zirconia crowns are metal-free, strong and made to match the shade of your natural teeth.",
 wa="Hi! I'd like information about zirconia crowns.",
 price=[("$3,900 MXN", "Zirconia crown · offer", "2027-01-31", "When you start treatment before January 31, 2027"),
        ("$450 MXN", "Your evaluation in January 2027", None, "With X-rays and a cleaning. Confirms whether your tooth needs a crown")],
 review="jaqueline",
 body="""
<h2>Signs a tooth may need a crown</h2>
<ul>
<li><strong>A very large filling</strong> that already covers most of the tooth.</li>
<li><strong>A cracked or broken tooth.</strong></li>
<li><strong>After a root canal</strong>, especially on molars.</li>
<li><strong>Severe wear</strong> from clenching or grinding.</li>
</ul>
<p>Only your dentist can confirm it with an evaluation; sometimes a filling is enough.</p>
<h2>Why zirconia</h2>
<p>Zirconia is a tooth-colored, metal-free material known for its strength, so it works well on back teeth that take the most chewing force while still looking natural.</p>
<h2>How it works</h2>
<ol>
<li><strong>Evaluation</strong> with X-rays to confirm the tooth can hold a crown.</li>
<li><strong>Tooth preparation</strong> and impressions so the crown fits precisely.</li>
<li><strong>Final placement</strong> and bite check.</li>
</ol>
""",
 faq=[("How many visits does a crown take?", "Usually more than one: one to prepare the tooth and another to place the final crown. We give you the schedule at your evaluation so you can plan your trips."),
      ("Will the crown match my other teeth?", "Yes. The crown is made to match the shape and shade of your natural teeth."),
      ("Do I need a crown after a root canal?", "Often, especially on molars, because the tooth becomes more fragile. We confirm it at your evaluation.")]),

dict(path="/en/braces-and-aligners/", alt="/brackets-y-alineadores/", crumb="Braces and aligners",
 title="Braces and Aligners in Juárez near El Paso | Dr. Santos Dental Clinic",
 desc="Braces and clear aligners in Ciudad Juárez, minutes from the Bridge of the Americas. We check your bite first, and you know your plan and costs before you start.",
 h1="Braces and aligners in Juárez, minutes from El Paso",
 intro="There are two ways to straighten your teeth: braces or aligners. We check your bite first, tell you which one fits your case, and you know the cost before you start.",
 wa="Hi! I'd like information about braces or aligners.",
 price=[("$3,000 MXN", "Braces · initial payment from", None, "Then payments of $600 MXN"),
        ("$12,000 MXN", "Aligners · initial payment from", None, "Then payments of $2,000 MXN a month"),
        EVAL], review="carolina",
 body="""
<h2>Braces or aligners?</h2>
<ul>
<li><strong>Braces:</strong> small brackets bonded to each tooth and joined by a wire. They stay on for the whole treatment, so they don't depend on you remembering to wear them.</li>
<li><strong>Aligners:</strong> clear trays you take out to eat and brush. To work, they have to be worn for the hours you're told.</li>
</ul>
<p>Not every case can be treated with aligners. An evaluation with X-rays confirms it.</p>
<h2>What can improve</h2>
<ul>
<li>Crowded or rotated teeth.</li>
<li>Gaps between teeth.</li>
<li>Some bite problems.</li>
</ul>
<h2>How it works</h2>
<ol>
<li><strong>Evaluation</strong> with X-rays to check your teeth, gums and bite.</li>
<li><strong>A healthy mouth first:</strong> cavities or swollen gums are treated before starting.</li>
<li><strong>Start of treatment</strong> with braces or aligners, according to your plan.</li>
<li><strong>Follow-up visits</strong> to adjust and check progress.</li>
<li><strong>At the end,</strong> retainers keep your teeth from moving back.</li>
</ol>
<h2>Coming from El Paso?</h2>
<p>We're minutes from the Bridge of the Americas and open Saturday and Sunday too, so your follow-ups can fit the days you already cross.</p>
""",
 faq=[("How long does treatment take?", "It depends on how much your teeth need to move. We give you an estimate for your case at the evaluation."),
      ("Does it hurt?", "It's normal to feel pressure or discomfort during the first days and after some adjustments."),
      ("Can adults get braces or aligners?", "Yes. What matters is that your teeth and gums are healthy; we check that at your evaluation."),
      ("How do payments work?", "Braces: initial payment from $3,000 MXN, then payments of $600 MXN. Aligners: initial payment from $12,000 MXN, then $2,000 MXN a month. We give you the total cost of your case at the evaluation, before you start.")]),

dict(path="/en/veneers/", alt="/carillas", crumb="Veneers",
 title="Veneers in Juárez near El Paso | Dr. Santos Dental Clinic",
 desc="Porcelain and resin veneers in Ciudad Juárez, minutes from El Paso. Improve color, shape and small gaps with an honest evaluation first.",
 h1="Veneers in Juárez, minutes from El Paso",
 intro="Veneers are thin, custom-made shells of porcelain or resin bonded to the front of your teeth to improve their color, shape, size or alignment.",
 wa="Hi! I'd like information about veneers.",
 price=[EVAL], review="carolina",
 body="""
<h2>What veneers can improve</h2>
<ul>
<li>Discoloration that whitening can't fix.</li>
<li>Minor chips and fractures.</li>
<li>Small gaps and slightly misaligned teeth.</li>
<li>Teeth that look too small or uneven.</li>
</ul>
<h2>Why patients like them</h2>
<ul>
<li>They imitate the translucency and shine of natural teeth.</li>
<li>They resist stains from coffee, tea and wine.</li>
<li>They require minimal preparation, preserving most of the healthy tooth.</li>
<li>The process is usually completed in two or three visits.</li>
</ul>
<h2>Is it right for you?</h2>
<p>Veneers are an esthetic treatment, and your gums and teeth need to be healthy first. At your evaluation we check your bite and tell you honestly whether veneers, whitening or another option fits your goal and budget.</p>
""",
 faq=[("How many visits do veneers take?", "Usually two or three visits. We plan them around your trips from El Paso."),
      ("Porcelain or resin?", "Both are options. We explain the differences in look, durability and price at your evaluation."),
      ("Will my teeth need to be prepared?", "Veneers require minimal preparation of the front surface of the tooth. We explain exactly what your case needs before starting.")]),

dict(path="/en/teeth-whitening/", alt="/blanqueamiento", crumb="Teeth whitening",
 title="Teeth Whitening in Juárez near El Paso | Dr. Santos Dental Clinic",
 desc="In-office teeth whitening in Ciudad Juárez, minutes from El Paso. No lamps or heat, with a dental check first. $2,500 MXN.",
 h1="Teeth whitening in Juárez, near El Paso",
 intro="Brighten your smile in one in-office session. We check your teeth first and use a whitening system that works without lamps or heat to keep the treatment comfortable.",
 wa="Hi! I'd like to book a teeth whitening.",
 price=[("$2,400 MXN", "December offer", "2026-12-23", "Through December 23, 2026"),
        ("$2,500 MXN", "In-office whitening", None, "Total price in Mexican pesos")],
 review="xenua",
 body="""
<h2>How we whiten</h2>
<p>We no longer use light-activated whitening, which can cause considerable sensitivity. Instead we use <strong>Whiteness HP Maxx</strong>, a chemically activated system that works without light or heat. It can lighten several shades in a single in-office session.</p>
<h2>Good to know before whitening</h2>
<ul>
<li><strong>Supervised whitening is considered safe.</strong> The most common effect is temporary sensitivity.</li>
<li><strong>Only natural teeth lighten.</strong> Fillings and crowns keep their color, so tell us if you have them on front teeth.</li>
<li><strong>A cleaning first helps</strong> by removing tartar and surface stains for a more even result.</li>
<li><strong>Coffee, wine and tobacco</strong> dull the result over time. On average, results last one to three years depending on your habits.</li>
</ul>
""",
 faq=[("Does whitening damage enamel?", "When it's done under professional supervision, whitening doesn't damage enamel. Some patients feel temporary sensitivity."),
      ("How long do results last?", "On average one to three years, depending on habits like coffee, wine and tobacco."),
      ("Will my fillings or crowns whiten?", "No. Only natural teeth lighten; restorations keep their color.")]),

dict(path="/en/root-canal/", alt="/endodoncia/", crumb="Root canal",
 title="Root Canal in Juárez near El Paso | Dr. Santos Dental Clinic",
 desc="Root canal treatment in Ciudad Juárez, minutes from El Paso. Save a tooth with an infected nerve, with X-rays and an evaluation first.",
 h1="Root canal treatment in Juárez, near El Paso",
 intro="When an infection reaches the nerve of a tooth, a root canal can save it instead of extracting it. We evaluate the tooth first and explain your options and costs.",
 wa="Hi! I think I need a root canal and I'd like an appointment.",
 price=[EVAL], review="rafael",
 body="""
<h2>Signs the nerve needs attention</h2>
<ol>
<li><strong>Pain that lingers</strong> after cold or heat.</li>
<li><strong>Pain when biting</strong> or touching the tooth.</li>
<li><strong>Swollen gums</strong> or a small bump near the tooth.</li>
<li><strong>A darkened tooth</strong> after a blow or a deep cavity.</li>
</ol>
<h2>What a root canal does</h2>
<p>In a root canal, the infected or inflamed nerve tissue inside the tooth is removed, and the canals are cleaned and sealed. The goal is to keep your natural tooth.</p>
<h2>After the root canal</h2>
<p>A tooth with a root canal, especially a molar, becomes more fragile and often needs a <a href="/en/zirconia-crowns/">crown</a> to protect it. We include this in your plan from the start so there are no surprises.</p>
<p><strong>Pain or swelling?</strong> Message us on WhatsApp as soon as possible.</p>
""",
 faq=[("How do I know if I need a root canal?", "Only an evaluation with X-rays can confirm it. Message us if you have pain, swelling or lasting sensitivity."),
      ("Will I need a crown afterwards?", "Often, especially on molars. We tell you at the evaluation and include it in your plan.")]),

dict(path="/en/el-paso-to-juarez/", alt="/pacientes-de-el-paso/", crumb="Visiting from El Paso",
 title="Visiting a Dentist in Juárez from El Paso: How It Works | Dr. Santos",
 desc="Step-by-step guide for El Paso patients: book on WhatsApp, cross the Bridge of the Americas and we pick you up. Hours, documents, payment and parking.",
 h1="Visiting our clinic from El Paso",
 intro="Our clinic is in Ciudad Juárez, minutes from the Bridge of the Americas. Here is exactly how a visit works, from booking to crossing back.",
 wa="Hi! I'm coming from El Paso. Can you help me book and arrange the pickup at the bridge?",
 price=[EVAL], review="rubi",
 body="""
<h2>Step by step</h2>
<ol>
<li><strong>Book on WhatsApp.</strong> Tell us what you need and that you're coming from El Paso. We confirm your date and time.</li>
<li><strong>Ask for your pickup.</strong> We pick you up at the Bridge of the Americas (Córdova) and bring you to the clinic.</li>
<li><strong>Your appointment.</strong> We start with a complete check-up and a clear plan with costs before any treatment.</li>
<li><strong>Crossing back.</strong> Bring the travel document you use to re-enter the US (passport, passport card or SENTRI card).</li>
</ol>
<h2>Prefer to drive?</h2>
<p>We're at Av. Plutarco Elías Calles 315 Sur, between Paseo Triunfo de la República and Av. Vicente Guerrero, a few meters from Walmart Monumental. Parking is available on José Borunda street, a few steps from the clinic.</p>
<h2>What to bring</h2>
<ul>
<li>A photo ID and your travel document.</li>
<li>A list of any medications you take.</li>
<li>Previous X-rays or treatment plans, if you have them.</li>
</ul>
<h2>Payment and insurance</h2>
<p>We accept cash, cards and bank transfers. We don't bill US insurers directly, but we provide the paperwork you need to file for reimbursement if your plan allows it. Check your coverage with your insurer before your visit.</p>
<h2>Hours</h2>
<p>Monday to Saturday 8:00 am – 7:00 pm and Sunday 10:00 am – 5:00 pm, by appointment only. Juárez and El Paso share the same time zone.</p>
""",
 faq=[("How do I request the pickup at the bridge?", "Ask for it when you book on WhatsApp and we'll confirm the details for your appointment."),
      ("Which bridge should I use?", "We pick you up at the Bridge of the Americas (Córdova)."),
      ("Can I use my US dental insurance?", "We don't bill insurers directly, but we give you the paperwork to file for reimbursement if your plan allows it."),
      ("Do you speak English?", "Yes. We can explain everything in English or Spanish.")]),
]
