#!/usr/bin/env python3
# Generates the 6 HTML pages for The Dental Point with shared partials.
import os, re

ROOT = "/home/user/The-Dental-Point"

PHONE = "8076690131"
WA = "918076690131"
CLINIC_PHONE = "9818077886"
MAPS = "https://www.google.com/maps/place/the+dental+point/@28.535914,77.2263702,17z"
MAP_EMBED = ("https://www.google.com/maps?q=the+dental+point,+28.535914,77.2263702&z=17&output=embed")

# ---------------------------------------------------------------- ICONS
IC = {
"arrow": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
"arrowUp": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M12 19V5M6 11l6-6 6 6"/></svg>',
"arrowL": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M19 12H5M11 18l-6-6 6-6"/></svg>',
"phone": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8.1 9.9a16 16 0 0 0 6 6l1.3-1.2a2 2 0 0 1 2.1-.5c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/></svg>',
"wa": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M17.5 14.4c-.3-.2-1.7-.9-2-1-.3-.1-.5-.2-.7.1-.2.3-.7 1-.9 1.2-.2.2-.3.2-.6.1-.3-.2-1.2-.5-2.3-1.4-.9-.8-1.4-1.7-1.6-2-.2-.3 0-.5.1-.6l.5-.5c.1-.2.2-.3.3-.5.1-.2 0-.4 0-.5l-.9-2.1c-.2-.5-.4-.5-.6-.5h-.6c-.2 0-.5.1-.8.4-.3.3-1 1-1 2.4s1.1 2.8 1.2 3c.2.2 2.1 3.2 5.1 4.5.7.3 1.3.5 1.7.6.7.2 1.4.2 1.9.1.6-.1 1.7-.7 2-1.4.2-.7.2-1.3.2-1.4-.1-.2-.3-.3-.6-.4zM12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2c-1.6 0-3.1-.4-4.4-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2z"/></svg>',
"pin": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/></svg>',
"clock": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.2 1.9"/></svg>',
"mail": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="m3.5 7 8.5 6 8.5-6"/></svg>',
"check": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9.2"/><path d="m8 12.4 2.6 2.6L16 9.6"/></svg>',
"checkSm": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6 9 17l-5-5"/></svg>',
"star": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="m12 2.6 2.9 5.9 6.5.9-4.7 4.6 1.1 6.5-5.8-3-5.8 3 1.1-6.5L2.6 9.4l6.5-.9z"/></svg>',
"google": '<svg viewBox="0 0 24 24"><path fill="#4285F4" d="M23 12.3c0-.8-.1-1.6-.2-2.3H12v4.5h6.2a5.3 5.3 0 0 1-2.3 3.5v2.9h3.7c2.2-2 3.4-5 3.4-8.6z"/><path fill="#34A853" d="M12 24c3.1 0 5.7-1 7.6-2.8l-3.7-2.9c-1 .7-2.3 1.1-3.9 1.1-3 0-5.5-2-6.4-4.7H1.8v3A11.9 11.9 0 0 0 12 24z"/><path fill="#FBBC05" d="M5.6 14.7a7.1 7.1 0 0 1 0-4.6v-3H1.8a12 12 0 0 0 0 10.7z"/><path fill="#EA4335" d="M12 4.7c1.7 0 3.2.6 4.4 1.7l3.3-3.3A11.6 11.6 0 0 0 12 0 11.9 11.9 0 0 0 1.8 6.1l3.8 3a7.1 7.1 0 0 1 6.4-4.4z"/></svg>',
"tooth": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3.2c-1.5 0-2.2.8-3.8.8C6.3 4 5 5.5 5 8c0 2.2.6 3.4 1.1 5.4.4 1.6.5 3 .8 4.6.3 1.6.8 2.8 1.8 2.8 1.3 0 1.4-1.6 1.7-3.4.3-1.7.5-3.2 1.6-3.2s1.3 1.5 1.6 3.2c.3 1.8.4 3.4 1.7 3.4 1 0 1.5-1.2 1.8-2.8.3-1.6.4-3 .8-4.6C18.4 11.4 19 10.2 19 8c0-2.5-1.3-4-3.2-4-1.6 0-2.3-.8-3.8-.8z"/></svg>',
"shield": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2.6 4.5 5.8v5.4c0 4.6 3.2 8.9 7.5 10.2 4.3-1.3 7.5-5.6 7.5-10.2V5.8z"/><path d="m9 12 2.2 2.2L15.2 10"/></svg>',
"sparkle": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3v4M12 17v4M3 12h4M17 12h4M5.6 5.6l2.8 2.8M15.6 15.6l2.8 2.8M18.4 5.6l-2.8 2.8M8.4 15.6l-2.8 2.8"/></svg>',
"award": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="9" r="6"/><path d="m8.2 14.2-1.4 7L12 18.6l5.2 2.6-1.4-7"/></svg>',
"heart": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M20.4 5.6a5.2 5.2 0 0 0-7.4 0L12 6.6l-1-1a5.2 5.2 0 1 0-7.4 7.4l8.4 8.4 8.4-8.4a5.2 5.2 0 0 0 0-7.4z"/></svg>',
"users": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M16 20v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="3.4"/><path d="M22 20v-2a4 4 0 0 0-3-3.9M16.5 3.6a4 4 0 0 1 0 7"/></svg>',
"micro": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M6 21h12M9 3h6M10 3v4.5L5.5 16A3 3 0 0 0 8.2 21h7.6a3 3 0 0 0 2.7-5L14 7.5V3"/><path d="M7.5 14h9"/></svg>',
"wallet": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M3 7.5A2.5 2.5 0 0 1 5.5 5H18a3 3 0 0 1 3 3v9a3 3 0 0 1-3 3H6a3 3 0 0 1-3-3z"/><path d="M3 8h15"/><circle cx="17" cy="13" r="1.4"/></svg>',
"siren": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M6 18v-5a6 6 0 0 1 12 0v5"/><path d="M4 18h16v3H4zM12 3v2M4.5 6.5 6 8M19.5 6.5 18 8"/></svg>',
"family": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><circle cx="7.5" cy="6.5" r="2.6"/><circle cx="16.5" cy="6.5" r="2.6"/><path d="M2.5 20v-2a4 4 0 0 1 4-4h2a4 4 0 0 1 4 4v2M13.5 20v-2a4 4 0 0 1 4-4h0a4 4 0 0 1 4 4v2"/></svg>',
"zoom": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5M11 8.5v5M8.5 11h5"/></svg>',
"close": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><path d="M6 6l12 12M18 6 6 18"/></svg>',
"drag": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M9 6 4 12l5 6M15 6l5 6-5 6"/></svg>',
"insta": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.4" cy="6.6" r="1.1" fill="currentColor" stroke="none"/></svg>',
"fb": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M14 9h3V6h-3c-2.2 0-4 1.8-4 4v2H8v3h2v7h3v-7h2.6l.4-3H13v-2c0-.6.4-1 1-1z"/></svg>',
"cal": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="16" rx="3"/><path d="M3 10h18M8 3v4M16 3v4"/></svg>',
"scan": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M3 8V5.5A2.5 2.5 0 0 1 5.5 3H8M16 3h2.5A2.5 2.5 0 0 1 21 5.5V8M21 16v2.5a2.5 2.5 0 0 1-2.5 2.5H16M8 21H5.5A2.5 2.5 0 0 1 3 18.5V16M7 12h10"/></svg>',
"leaf": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M11 20A7 7 0 0 1 4 13c0-6 5.5-9.5 16-9.5C20 12 16.5 20 11 20z"/><path d="M4.5 20c2-4 5-7 9.5-9"/></svg>',
"brush": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="m4 20 4.5-4.5"/><path d="M14.5 3.5 20.5 9.5 12 18l-6-6z"/><path d="m9 9 6 6"/></svg>',
"crown": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M3 8l3.5 3L12 4l5.5 7L21 8l-1.8 10H4.8z"/></svg>',
"smile": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M8 14a4.6 4.6 0 0 0 8 0M9 9.5h.01M15 9.5h.01"/></svg>',
"quote": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M9.4 6.2 7.9 9.1c1.6.3 2.6 1.5 2.6 3.1 0 1.9-1.4 3.3-3.3 3.3S4 14.1 4 12c0-2.6 1.4-5 3.5-6.6zm9 0-1.5 2.9c1.6.3 2.6 1.5 2.6 3.1 0 1.9-1.4 3.3-3.3 3.3S13 14.1 13 12c0-2.6 1.4-5 3.5-6.6z"/></svg>',
}

def icon(name, cls=""):
    svg = IC[name]
    if cls:
        svg = svg.replace("<svg ", '<svg class="%s" ' % cls, 1)
    return svg

# ---------------------------------------------------------------- SERVICES DATA
SERVICES = [
 ("checkup","Dental Checkup","scan","Diagnostics",
  "A thorough oral examination with digital X-rays to catch problems early — before they ever become painful or expensive."),
 ("cleaning","Teeth Cleaning","sparkle","Hygiene",
  "Ultrasonic scaling and polishing that lifts away plaque, tartar and stains, leaving your mouth genuinely fresh."),
 ("root-canal","Root Canal","tooth","Endodontics",
  "Single-sitting, virtually painless RCT using rotary endodontics and apex locators to save your natural tooth."),
 ("implant","Dental Implant","micro","Surgical",
  "Titanium implants that replace missing teeth permanently — restoring your bite, your profile and your confidence."),
 ("smile-makeover","Smile Makeover","smile","Cosmetic",
  "Veneers, contouring and whitening planned together as one design, so the result looks natural, never manufactured."),
 ("braces","Braces &amp; Aligners","brush","Orthodontics",
  "Metal, ceramic or clear aligners to straighten crowded and gapped teeth, with plans for teens and adults alike."),
 ("extraction","Tooth Extraction","shield","Oral Surgery",
  "Gentle removals including impacted wisdom teeth, done under effective local anaesthesia with clear aftercare."),
 ("crowns","Crowns &amp; Bridges","crown","Restorative",
  "Zirconia and metal-free crowns colour-matched to your smile, rebuilding strength on broken or root-treated teeth."),
 ("dentures","Dentures","tooth","Prosthetics",
  "Comfortable complete and partial dentures — including flexible and implant-supported options that stay put."),
 ("kids","Kids Dentistry","family","Pedodontics",
  "Fluoride, sealants and fillings in a calm, unhurried setting that helps children feel safe in the dental chair."),
 ("whitening","Teeth Whitening","sparkle","Cosmetic",
  "In-clinic and take-home whitening that lightens years of tea, coffee and tobacco stains without harming enamel."),
 ("gum","Gum Treatment","leaf","Periodontics",
  "Deep cleaning, curettage and gum care for bleeding, swelling and receding gums — the foundation of every smile."),
]

WHY = [
 ("award","Experienced Dentist","Dr. Pooja Gaur brings 15+ years and an ex-residency at DDUH to every single case she treats."),
 ("micro","Modern Equipment","Digital RVG X-ray, rotary endodontics, ultrasonic scalers and apex locators — precision at every step."),
 ("wallet","Affordable Care","Honest, itemised treatment plans. No upselling, no surprise bills, and easy payment options."),
 ("shield","Strict Sterilization","Autoclaved instruments, single-use disposables and a documented protocol for every chair, every patient."),
 ("siren","Emergency Support","Sudden pain, swelling or a broken tooth? Call us and we will fit you in — same day wherever possible."),
 ("family","Family Friendly","From a toddler's first checkup to grandparents' dentures, the whole family is cared for under one roof."),
]

TESTIMONIALS = [
 ("Rohit Sharma","Saket, Delhi","G","5",
  "I had put off a root canal for two years out of pure fear. Dr. Pooja finished it in one sitting and I honestly felt nothing. The clinic is spotless and she explains every single step before doing it."),
 ("Anjali Verma","Malviya Nagar","A","5",
  "Took my 6-year-old here after a bad experience elsewhere. She was so patient with him — no forcing, no scolding. He now actually asks when we are going back to the tooth doctor."),
 ("Mohammed Faizan","Greater Kailash","M","5",
  "Got a zirconia crown done. The colour match is perfect, nobody can tell which tooth it is. Fair pricing too — she told me upfront what was needed and what could wait."),
 ("Priya Nair","Hauz Khas","P","4",
  "Very clean set-up and genuinely honest advice. I was told by another clinic that I needed four fillings; here only one actually needed work. That honesty earned my whole family as patients."),
 ("Suresh Gupta","Panchsheel Park","S","5",
  "Complete dentures for my father at 74. Dr. Gaur took her time with the fitting and adjusted them twice at no extra cost. He is eating normally again after years."),
 ("Neha Kapoor","Sheikh Sarai","N","5",
  "Scaling and whitening before my wedding. The difference showed in every photograph. Warm staff, zero waiting time when you book a slot."),
]

FAQS = [
 ("appointments","Do I need an appointment, or can I just walk in?",
  "Walk-ins are welcome and we do our best to accommodate everyone, but a booked slot means you are seen at your time with no waiting. You can book on WhatsApp at <a href=\"https://wa.me/{wa}\" target=\"_blank\" rel=\"noopener\">{phone}</a> or call the clinic directly."),
 ("appointments","What happens at a first visit?",
  "Your first visit is a full oral examination — every tooth, your gums, your bite and, where needed, a digital X-ray. Dr. Gaur then walks you through exactly what she found, what is urgent, what can wait, and what each option costs, before anything is started."),
 ("appointments","How long does a typical appointment take?",
  "A consultation and checkup takes about 20–30 minutes. Cleaning is around 40 minutes, a single-sitting root canal 45–90 minutes depending on the tooth, and crown fitting about 30 minutes. We will always tell you the expected time when you book."),
 ("root-canal","Is a root canal painful?",
  "This is the question we hear most, and the honest answer is no. The pain people remember is from the infection, not the treatment. With modern local anaesthesia and rotary instruments, most patients describe it as no worse than a filling — many say they felt nothing at all."),
 ("root-canal","Can a root canal be finished in one visit?",
  "In most cases, yes. Using rotary endodontics and an apex locator, uncomplicated cases are completed in a single sitting. Teeth with severe infection, curved canals or a re-treatment may need two visits so the canal can be properly medicated in between."),
 ("root-canal","Do I really need a crown afterwards?",
  "For back teeth, yes — a root-treated tooth becomes brittle and can fracture under chewing force, and a fracture usually means losing the tooth. A crown protects that investment. For some front teeth a well-bonded filling can be enough, and we will tell you honestly which applies to you."),
 ("kids","At what age should my child first see a dentist?",
  "By the first birthday, or within six months of the first tooth appearing. Early visits are short, friendly and mostly about making the chair feel normal — that alone prevents a lifetime of dental anxiety."),
 ("kids","My child is terrified of dentists. What do you do differently?",
  "We never rush and we never force. The first appointment may be nothing more than sitting in the chair, counting teeth and going home with a sticker. Trust is built visit by visit, and treatment only starts when the child is comfortable."),
 ("kids","Are milk teeth worth treating if they will fall out anyway?",
  "Absolutely. Milk teeth hold space for permanent teeth, and an infected one can damage the developing tooth underneath as well as cause real pain. Early fillings and sealants are simple; neglected milk teeth rarely stay simple."),
 ("emergency","I am in severe pain right now. What should I do?",
  "Call us immediately at <a href=\"tel:+91{phone}\">{phone}</a>. Dental emergencies are prioritised and we will fit you in the same day wherever possible. Until you reach us, rinse with warm salt water and use a cold compress on the outside of the cheek."),
 ("emergency","My tooth was knocked out in an accident — can it be saved?",
  "Possibly, if you act fast. Hold the tooth by the crown, never the root, rinse it gently in milk or saline without scrubbing, and either place it back in the socket or keep it in milk. Reach us within 30–60 minutes for the best chance of saving it."),
 ("emergency","What counts as a dental emergency?",
  "Severe or throbbing toothache, facial swelling, bleeding that will not stop, a knocked-out or fractured tooth, a lost crown on a sensitive tooth, or an abscess. Swelling that reaches your eye or throat needs immediate attention — call us straight away."),
 ("payments","What payment methods do you accept?",
  "Cash, UPI, all major debit and credit cards, and bank transfer. For longer treatment plans such as implants, full-mouth rehabilitation or orthodontics, payment can be staged across appointments."),
 ("payments","Will I know the cost before treatment starts?",
  "Always. After the examination you receive a clear, itemised plan with the cost of each procedure and what is optional. Nothing is started without your go-ahead, and if something unexpected is found mid-treatment we stop and discuss it first."),
 ("payments","Do you accept dental insurance or cashless claims?",
  "We provide detailed invoices, prescriptions and treatment records that you can submit for reimbursement to your insurer or corporate plan. Bring your policy details along and we will make sure the paperwork is complete."),
]

GALLERY = [
 ("g1.jpg","clinic","Treatment Room","Fully Equipped Operatory","Our primary operatory with digital imaging and a fully sterilised instrument tray ready for every patient."),
 ("g2.jpg","clinic","Consultation Suite","Digital Diagnostics","A glass-partitioned consultation and treatment suite with on-screen X-ray review beside the chair."),
 ("g3.jpg","clinic","Second Operatory","Sterilization Zone","Second chair with the autoclave and sterilisation cabinet — instruments are packed, sealed and dated."),
 ("g4.jpg","interior","Reception","Waiting Lounge","A calm, softly lit reception with comfortable seating, reading material and a warm welcome."),
 ("g5.jpg","interior","Patient Lounge","Comfort First","Our lounge is designed to feel more like a living room than a clinic — because nervous patients heal faster."),
 ("g6.jpg","exterior","Clinic Entrance","The Dental Point","The clinic frontage — easy to spot, street level and step-free from the pavement."),
]

# ---------------------------------------------------------------- PARTIALS
def head(title, desc, page, extra_css=""):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="theme-color" content="#C9A227">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="author" content="The Dental Point">
<meta name="robots" content="index, follow">

<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="images/logo.png">
<meta property="og:locale" content="en_IN">

<link rel="icon" type="image/png" href="images/logo.png">
<link rel="apple-touch-icon" href="images/logo.png">

<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;0,500;0,600;1,300;1,400&family=Jost:wght@200;300;400;500;600&display=swap" rel="stylesheet">

<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/aos@2.3.4/dist/aos.css">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/swiper@11/swiper-bundle.min.css">

<link rel="stylesheet" href="css/style.css">
<link rel="stylesheet" href="css/animation.css">
<link rel="stylesheet" href="css/responsive.css">
{extra_css}</head>"""

def loader():
    return """
<!-- ============ LOADER ============ -->
<div class="loader" id="loader">
  <div class="loader__inner">
    <span class="loader__glow"></span>
    <span class="loader__ring"></span>
    <span class="loader__ring loader__ring--2"></span>
    <img src="images/logo.png" alt="The Dental Point" class="loader__logo">
    <div class="loader__bar"><span></span></div>
    <p class="loader__text">Premium Dental Care</p>
  </div>
</div>

<!-- ============ PAGE TRANSITION CURTAIN ============ -->
<div class="page-curtain" id="curtain" aria-hidden="true">
  <span class="page-curtain__col"></span><span class="page-curtain__col"></span>
  <span class="page-curtain__col"></span><span class="page-curtain__col"></span>
  <span class="page-curtain__col"></span>
</div>

<div class="scroll-progress" id="scrollProgress"></div>
"""

NAVITEMS = [("index.html","Home"),("about.html","About"),("services.html","Services"),
            ("gallery.html","Gallery"),("faq.html","FAQ"),("contact.html","Contact")]

def nav(active):
    links = "\n        ".join(
        f'<a href="{h}" class="nav__link{" is-active" if h==active else ""}">{t}</a>'
        for h,t in NAVITEMS)
    dlinks = "\n    ".join(
        f'<a href="{h}" class="nav-drawer__link"><span>0{i+1}</span>{t}</a>'
        for i,(h,t) in enumerate(NAVITEMS))
    return f"""
<!-- ============ NAVBAR ============ -->
<header class="nav" id="nav">
  <div class="nav__inner">
    <a href="index.html" class="nav__logo" aria-label="The Dental Point — Home">
      <img src="images/logo.png" alt="The Dental Point logo">
    </a>

    <nav class="nav__menu" aria-label="Primary">
        {links}
    </nav>

    <div class="nav__cta">
      <a href="tel:+91{PHONE}" class="nav__phone">{icon('phone')}<span>{PHONE}</span></a>
      <a href="contact.html#book" class="btn btn--gold btn--sm">Book <span>Appointment</span></a>
      <button class="nav__burger" id="burger" aria-label="Open menu" aria-expanded="false" aria-controls="drawer">
        <span></span><span></span><span></span>
      </button>
    </div>
  </div>
</header>

<!-- ============ MOBILE DRAWER ============ -->
<div class="nav-drawer" id="drawer">
    {dlinks}
  <div class="nav-drawer__foot">
    <a href="contact.html#book" class="btn btn--gold">Book Appointment {icon('arrow')}</a>
    <p class="nav-drawer__meta">WhatsApp / Call &nbsp;<strong>{PHONE}</strong></p>
    <p class="nav-drawer__meta">Open Monday – Sunday</p>
  </div>
</div>
"""

def floaty():
    return f"""
<!-- ============ FLOATING ACTIONS ============ -->
<div class="floaty">
  <a href="https://wa.me/{WA}?text=Hello%20The%20Dental%20Point%2C%20I%27d%20like%20to%20book%20an%20appointment." target="_blank" rel="noopener" class="floaty__btn floaty__btn--wa" aria-label="Chat on WhatsApp">
    {icon('wa')}<span class="floaty__tip">WhatsApp Us</span>
  </a>
  <a href="tel:+91{PHONE}" class="floaty__btn floaty__btn--call" aria-label="Call the clinic">
    {icon('phone')}<span class="floaty__tip">Emergency Call</span>
  </a>
</div>
<button class="to-top" id="toTop" aria-label="Back to top">{icon('arrowUp')}</button>
"""

def cta_band(title="Ready for a smile you don&rsquo;t hide?", text="Book a consultation with Dr. Pooja Gaur. Honest advice, a clear plan and a price you know before we begin."):
    return f"""
<!-- ============ CTA BAND ============ -->
<section class="cta-band">
  <img src="images/logo.png" alt="" class="cta-band__deco" aria-hidden="true">
  <div class="container">
    <div class="cta-band__inner">
      <div data-anim="fade-up">
        <p class="eyebrow">Your Appointment</p>
        <h2>{title}</h2>
        <p>{text}</p>
      </div>
      <div class="cta-band__actions" data-anim="fade-up" data-delay="0.12">
        <a href="contact.html#book" class="btn btn--gold">Book Appointment {icon('arrow')}</a>
        <a href="https://wa.me/{WA}" target="_blank" rel="noopener" class="btn btn--ghost">{icon('wa')} WhatsApp</a>
      </div>
    </div>
  </div>
</section>
"""

def footer():
    svc_links = "\n        ".join(
        f'<a href="services.html#{sid}">{name}</a>' for sid,name,_,_,_ in SERVICES[:6])
    quick = "\n        ".join(f'<a href="{h}">{t}</a>' for h,t in NAVITEMS)
    return f"""
<!-- ============ FOOTER ============ -->
<footer class="footer">
  <div class="container">
    <div class="footer__grid">

      <div class="footer__col footer__col--brand">
        <img src="images/logo.png" alt="The Dental Point" class="footer__logo">
        <p class="footer__about">
          A multispeciality dental clinic in New Delhi led by Dr. Pooja Gaur, B.D.S. (Ex-Resident, DDUH).
          Caring for over 9,000 smiles since 2011 with honest advice, modern equipment and uncompromising sterilisation.
        </p>
        <div class="footer__socials">
          <a href="https://wa.me/{WA}" target="_blank" rel="noopener" aria-label="WhatsApp">{icon('wa')}</a>
          <a href="{MAPS}" target="_blank" rel="noopener" aria-label="Find us on Google Maps">{icon('pin')}</a>
          <a href="tel:+91{PHONE}" aria-label="Call us">{icon('phone')}</a>
          <a href="https://instagram.com" target="_blank" rel="noopener" aria-label="Instagram">{icon('insta')}</a>
        </div>
      </div>

      <div class="footer__col">
        <h5>Quick Links</h5>
        <nav class="footer__links">
        {quick}
        </nav>
      </div>

      <div class="footer__col">
        <h5>Services</h5>
        <nav class="footer__links">
        {svc_links}
        <a href="services.html">View All Services</a>
        </nav>
      </div>

      <div class="footer__col footer__col--contact">
        <h5>Get In Touch</h5>
        <div class="footer__contact">
          <div>{icon('wa')}<span><a href="https://wa.me/{WA}" target="_blank" rel="noopener">WhatsApp {PHONE}</a></span></div>
          <div>{icon('phone')}<span><a href="tel:+91{PHONE}">Emergency {PHONE}</a><br><a href="tel:+91{CLINIC_PHONE}">Clinic {CLINIC_PHONE}</a></span></div>
          <div>{icon('clock')}<span>Monday &ndash; Sunday<br>10:00 AM &ndash; 8:00 PM</span></div>
          <div>{icon('pin')}<span><a href="{MAPS}" target="_blank" rel="noopener">The Dental Point, New Delhi &ndash; 110017</a></span></div>
        </div>
      </div>

    </div>

    <div class="footer__bar">
      <p>&copy; <span data-year>2026</span> The Dental Point &middot; Multispeciality Dental Clinic. All rights reserved.</p>
      <p>Dr. Pooja Gaur, B.D.S. (Ex-Resident, DDUH) &middot; Designed with care.</p>
    </div>
  </div>
</footer>
"""

def scripts(extra=""):
    return f"""
<!-- ============ LIBRARIES (CDN) ============ -->
<script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/gsap.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/ScrollTrigger.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/@studio-freight/lenis@1.0.42/dist/lenis.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/aos@2.3.4/dist/aos.js"></script>
<script src="https://cdn.jsdelivr.net/npm/swiper@11/swiper-bundle.min.js"></script>

<!-- ============ SITE SCRIPTS ============ -->
<script src="js/script.js"></script>
<script src="js/gsap.js"></script>
{extra}
<script>
  if (window.AOS) {{
    AOS.init({{
      duration: 900,
      easing: 'ease-out-cubic',
      once: true,
      offset: 90,
      disable: function () {{ return window.matchMedia('(prefers-reduced-motion: reduce)').matches; }}
    }});
    document.addEventListener('tdp:ready', function () {{ AOS.refreshHard(); }});
  }}
</script>
</body>
</html>"""

def page_hero(title_html, sub, crumb):
    crumbs = " ".join(
        (f'<a href="{h}">{t}</a>' if h else f'<span>{t}</span>') + (' <i>&mdash;</i>' if i < len(crumb)-1 else '')
        for i,(h,t) in enumerate(crumb))
    return f"""
<!-- ============ PAGE HERO ============ -->
<section class="page-hero">
  <img src="images/logo.png" alt="" class="page-hero__watermark" aria-hidden="true">
  <div class="container">
    <div class="page-hero__inner">
      <p class="eyebrow eyebrow--center" data-aos="luxe-blur">The Dental Point</p>
      <h1 data-split>{title_html}</h1>
      <p data-aos="luxe-up" data-aos-delay="120">{sub}</p>
      <div class="crumbs" data-aos="fade-up" data-aos-delay="200">{crumbs}</div>
    </div>
  </div>
</section>
"""

def svc_card(i, sid, name, ic, tag, desc, link=True):
    return f"""        <article class="svc-card" id="{sid}">
          <div class="svc-card__media">
            <div class="svc-card__img reveal-img">
              <img src="images/services/{sid}.jpg" alt="{re.sub('&amp;','and',name)} at The Dental Point" loading="lazy" width="1264" height="848">
            </div>
            <span class="svc-card__no">{i:02d}</span>
            <span class="svc-card__ic">{icon(ic)}</span>
          </div>
          <div class="svc-card__body">
            <h3>{name}</h3>
            <p>{desc}</p>
            <div class="svc-card__foot">
              <span class="svc-card__tag">{tag}</span>
              <a href="contact.html#book" class="svc-card__arrow" aria-label="Book {re.sub('&amp;','and',name)}">{icon('arrow')}</a>
            </div>
          </div>
        </article>"""

def testimonial_slides():
    out = []
    for name, place, initial, stars, text in TESTIMONIALS:
        s = "".join(icon('star') for _ in range(int(stars)))
        empty = "".join('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4" opacity=".35"><path d="m12 2.6 2.9 5.9 6.5.9-4.7 4.6 1.1 6.5-5.8-3-5.8 3 1.1-6.5L2.6 9.4l6.5-.9z"/></svg>' for _ in range(5-int(stars)))
        out.append(f"""          <div class="swiper-slide">
            <article class="testi-card">
              <div class="testi-card__top">
                <div class="stars" aria-label="{stars} out of 5 stars">{s}{empty}</div>
                <span class="g-badge">{icon('google')} Google</span>
              </div>
              <p class="testi-card__txt">&ldquo;{text}&rdquo;</p>
              <div class="testi-card__by">
                <span class="avatar">{initial}</span>
                <div><b>{name}</b><span>{place}</span></div>
              </div>
            </article>
          </div>""")
    return "\n".join(out)

def testimonials_section(dark=True):
    cls = "section section--dark" if dark else "section section--cream"
    return f"""
<!-- ============ TESTIMONIALS ============ -->
<section class="{cls}" id="testimonials">
  <div class="container">
    <div class="section-head section-head--center">
      <p class="eyebrow eyebrow--center">Patient Stories</p>
      <h2 data-split>Trusted by families<br>across South Delhi</h2>
      <p>Real reviews from people who walked in nervous and walked out smiling.</p>
    </div>

    <div class="rating-strip" data-aos="luxe-scale">
      <div class="rating-strip__b"><b>4.1&#9733;</b><span>Google Rating</span></div>
      <span class="rating-strip__sep"></span>
      <div class="rating-strip__b"><b>9,000+</b><span>Happy Patients</span></div>
      <span class="rating-strip__sep"></span>
      <div class="rating-strip__b"><b>15+</b><span>Years of Care</span></div>
      <span class="rating-strip__sep"></span>
      <div class="rating-strip__b"><b>2011</b><span>Serving Since</span></div>
    </div>

    <div class="swiper testi-swiper">
      <div class="swiper-wrapper">
{testimonial_slides()}
      </div>
      <div class="swiper-pagination"></div>
    </div>

    <div class="swiper-nav">
      <button id="testiPrev" aria-label="Previous review">{icon('arrowL')}</button>
      <button id="testiNext" aria-label="Next review">{icon('arrow')}</button>
    </div>
  </div>
</section>
"""

def why_section():
    cards = "\n".join(f"""      <article class="why-card">
        <span class="why-card__no">{i+1:02d}</span>
        <div class="why-card__ic">{icon(ic)}</div>
        <h3>{title}</h3>
        <p>{text}</p>
      </article>""" for i,(ic,title,text) in enumerate(WHY))
    return f"""
<!-- ============ WHY CHOOSE US ============ -->
<section class="section section--cream" id="why">
  <span class="deco-blob deco-blob--gold deco-blob--1"></span>
  <div class="container">
    <div class="section-head section-head--center">
      <p class="eyebrow eyebrow--center">Why The Dental Point</p>
      <h2 data-split>Six reasons patients<br>keep coming back</h2>
      <p>Good dentistry is not only about equipment. It is about being told the truth, being treated gently and never feeling rushed.</p>
    </div>
    <div class="why-grid">
{cards}
    </div>
  </div>
</section>
"""

def dentist_section(dark=False):
    cls = "section section--dark dentist" if dark else "section dentist"
    specialties = ["General Dentistry","Root Canal","Cosmetic Dentistry","Smile Design","Pediatric Dentistry"]
    chips = "\n          ".join(f'<span class="chip">{s}</span>' for s in specialties)
    return f"""
<!-- ============ MEET YOUR DENTIST ============ -->
<section class="{cls}" id="dentist">
  <span class="deco-blob deco-blob--gold deco-blob--2"></span>
  <div class="container">
    <div class="dentist__grid">

      <div class="dentist__media" data-aos="luxe-scale">
        <span class="dentist__ring" aria-hidden="true"></span>
        <div class="dentist__frame reveal-img" data-zoom-img>
          <img src="images/dr.png" alt="Dr. Pooja Gaur, Founder and Lead Dentist at The Dental Point" width="720" height="1481">
        </div>
        <div class="dentist__badge dentist__badge--1" data-mouse="16">
          {icon('shield')}
          <div><b>Verified &amp; Trusted</b><span>Since 2011</span></div>
        </div>
        <div class="dentist__badge dentist__badge--2" data-mouse="10">
          {icon('award')}
          <div><b>Ex-Resident, DDUH</b><span>B.D.S.</span></div>
        </div>
      </div>

      <div class="dentist__content">
        <p class="eyebrow" data-aos="luxe-blur">Meet Your Dentist</p>
        <h2 class="dentist__name" data-split>Dr. Pooja Gaur</h2>
        <p class="dentist__role" data-aos="fade-up">Founder &amp; Lead Dentist &middot; B.D.S.</p>
        <p class="dentist__bio" data-aos="luxe-up">
          With over fifteen years of clinical experience, Dr. Gaur has built her practice on patience,
          precision and honesty, treating every patient with compassion and care. She trained as a resident
          at Deen Dayal Upadhyay Hospital and has since guided more than nine thousand patients &mdash; from
          anxious first-timers to complex full-mouth rehabilitations &mdash; through treatment they actually understand.
        </p>

        <blockquote class="quote" data-aos="luxe-up" data-aos-delay="100">
          A visit to the dentist shouldn&rsquo;t feel clinical and cold &mdash; it should feel like being looked after.
        </blockquote>

        <div class="counters" data-anim-group>
          <div class="counter">
            <div class="counter__num"><span data-count="15">0</span><i>+</i></div>
            <div class="counter__lbl">Years Experience</div>
          </div>
          <div class="counter">
            <div class="counter__num"><span data-count="9000">0</span><i>+</i></div>
            <div class="counter__lbl">Patients</div>
          </div>
          <div class="counter">
            <div class="counter__num"><span data-count="4.1" data-decimals="1">0</span><i>&#9733;</i></div>
            <div class="counter__lbl">Google Rating</div>
          </div>
        </div>

        <div class="chips" data-aos="fade-up" data-aos-delay="120">
          <p class="sr-only">Specialties</p>
          {chips}
        </div>

        <div class="flex-actions mt-3" data-aos="fade-up" data-aos-delay="160">
          <a href="contact.html#book" class="btn btn--gold">Book With Dr. Gaur {icon('arrow')}</a>
          <a href="about.html" class="btn btn--outline">Her Story</a>
        </div>
      </div>

    </div>
  </div>
</section>
"""

def before_after(dark=True):
    cls = "section section--dark" if dark else "section"
    return f"""
<!-- ============ BEFORE / AFTER ============ -->
<section class="{cls}" id="transformations">
  <div class="container">
    <div class="section-head section-head--center">
      <p class="eyebrow eyebrow--center">Before &amp; After</p>
      <h2 data-split>Smile Transformations</h2>
      <p>Drag the handle to see the difference careful, unhurried dentistry makes. Results shown are representative of treatments performed at the clinic.</p>
    </div>

    <div class="ba" data-aos="luxe-scale">
      <img src="images/after.jpg" alt="Smile after treatment" class="ba__after" width="1200" height="900">
      <div class="ba__before-wrap">
        <img src="images/before.jpg" alt="Smile before treatment" width="1200" height="900">
      </div>
      <span class="ba__tag ba__tag--b">Before</span>
      <span class="ba__tag ba__tag--a">After</span>
      <div class="ba__handle"><span class="ba__knob">{icon('drag')}</span></div>
    </div>
    <p class="ba__hint">&#8592; Drag to compare &#8594;</p>
  </div>
</section>
"""

def marquee():
    words = ["Painless Root Canals","Digital X-Ray","Zirconia Crowns","Implants","Smile Design",
             "Kids Dentistry","Clear Aligners","Same-Day Emergency","Strict Sterilisation"]
    items = "\n      ".join(f'<span class="marquee__item"><i></i>{w}</span>' for w in words)
    return f"""
<!-- ============ MARQUEE ============ -->
<div class="marquee" aria-hidden="true">
  <div class="marquee__track">
      {items}
  </div>
</div>
"""

# ================================================================ PAGES
def build_index():
    svc_cards = "\n".join(svc_card(i+1,*s) for i,s in enumerate(SERVICES[:6]))
    steps = [("Consult","We listen first, examine thoroughly and take a digital X-ray only where it is needed."),
             ("Diagnose","You see your own scans on screen while Dr. Gaur explains exactly what she has found."),
             ("Plan","An itemised plan with costs, priorities and options. Nothing begins without your yes."),
             ("Treat &amp; Review","Gentle treatment, clear aftercare, and a follow-up to be sure it healed properly.")]
    step_html = "\n".join(f"""      <div class="step">
        <div class="step__no">{i+1}</div>
        <div><h4>{t}</h4><p>{d}</p></div>
      </div>""" for i,(t,d) in enumerate(steps))

    body = f"""<body>
{loader()}
{nav('index.html')}

<main>

<!-- ============ HERO ============ -->
<section class="hero" id="hero">
  <div class="hero__media" data-mouse="18">
    <video id="heroVideo" src="images/hero-video.mp4" poster="images/hero-poster.jpg"
           autoplay muted loop playsinline preload="metadata" aria-hidden="true"></video>
  </div>
  <div class="hero__overlay"></div>
  <div class="hero__grain"></div>

  <div class="hero__inner">
    <div class="container">
      <div class="hero__grid">

        <div class="hero__content">
          <span class="hero__eyebrow"><i></i> Multispeciality Dental Clinic &middot; New Delhi</span>
          <h1 class="hero__title">Premium Dental Care<br>For <span class="gold-text italic-accent">Every Smile</span></h1>
          <p class="hero__sub">Healthy smiles begin with trusted dental care. Fifteen years of gentle, precise,
            honest dentistry led by Dr. Pooja Gaur.</p>
          <div class="hero__actions">
            <a href="contact.html#book" class="btn btn--gold">Book Appointment {icon('arrow')}</a>
            <a href="services.html" class="btn btn--ghost">Explore Services</a>
          </div>
        </div>

        <div class="hero__cards" data-mouse="26">
          <div class="glass-card">
            <span class="glass-card__ic">{icon('cal')}</span>
            <div><div class="glass-card__t">Since 2011</div><div class="glass-card__s">Trusted Practice</div></div>
          </div>
          <div class="glass-card">
            <span class="glass-card__ic">{icon('users')}</span>
            <div><div class="glass-card__t">9000+</div><div class="glass-card__s">Happy Patients</div></div>
          </div>
          <div class="glass-card">
            <span class="glass-card__ic">{icon('award')}</span>
            <div><div class="glass-card__t">15+ Years</div><div class="glass-card__s">Clinical Experience</div></div>
          </div>
        </div>

      </div>
    </div>
  </div>

  <div class="hero__scroll">
    <span>Scroll</span>
    <span class="hero__scroll-line"></span>
  </div>

  <div class="hero__strip">
    <div class="hero__strip-inner">
      <span>{icon('checkSm')} Painless Root Canal</span>
      <span>{icon('checkSm')} Digital Diagnosis</span>
      <span>{icon('checkSm')} Strict Sterilisation</span>
      <span>{icon('checkSm')} Open Mon &ndash; Sun</span>
      <span>{icon('checkSm')} Emergency Care</span>
    </div>
  </div>
</section>

{marquee()}

<!-- ============ ABOUT ============ -->
<section class="section" id="about">
  <div class="container">
    <div class="split">

      <div class="split__media">
        <div class="media-stack">
          <div class="media-stack__main reveal-img" data-zoom-img>
            <img src="images/g1.jpg" alt="Treatment room at The Dental Point" loading="lazy" width="1050" height="1400">
          </div>
          <div class="media-stack__sub reveal-img">
            <img src="images/g4.jpg" alt="Reception and waiting lounge" loading="lazy" width="1195" height="896">
          </div>
          <div class="media-stack__badge" data-float="10">
            <b>15+</b><span>Years of Care</span>
          </div>
        </div>
      </div>

      <div class="split__content">
        <p class="eyebrow" data-aos="luxe-blur">About The Clinic</p>
        <h2 data-split>A calm, modern clinic<br>built on honesty</h2>
        <div class="divider-gold"></div>
        <p class="lead" data-aos="luxe-up">
          The Dental Point is a multispeciality dental clinic in New Delhi where treatment is explained before
          it is performed, and never recommended unless it is genuinely needed.
        </p>

        <ul class="about__list" data-anim-group>
          <li>{icon('check')}<span><b>Digital diagnosis.</b> RVG X-rays reviewed with you on screen, so you can see what we see.</span></li>
          <li>{icon('check')}<span><b>Sterilisation you can trust.</b> Autoclaved, sealed and dated instrument packs opened in front of you.</span></li>
          <li>{icon('check')}<span><b>One dentist, start to finish.</b> Dr. Gaur personally handles your case &mdash; no passing you between hands.</span></li>
          <li>{icon('check')}<span><b>Open every day.</b> Monday to Sunday, with emergency slots kept aside for pain and swelling.</span></li>
        </ul>

        <div class="counters" data-anim-group>
          <div class="counter"><div class="counter__num"><span data-count="9000">0</span><i>+</i></div><div class="counter__lbl">Patients</div></div>
          <div class="counter"><div class="counter__num"><span data-count="15">0</span><i>+</i></div><div class="counter__lbl">Years Experience</div></div>
          <div class="counter"><div class="counter__num"><span data-count="4.1" data-decimals="1">0</span><i>&#9733;</i></div><div class="counter__lbl">Google Rating</div></div>
        </div>

        <div class="flex-actions mt-3" data-aos="fade-up">
          <a href="about.html" class="btn btn--gold">More About Us {icon('arrow')}</a>
          <a href="gallery.html" class="btn btn--outline">See The Clinic</a>
        </div>
      </div>

    </div>
  </div>
</section>

<!-- ============ SERVICES ============ -->
<section class="section section--cream" id="services">
  <div class="container">
    <div class="section-head section-head--center">
      <p class="eyebrow eyebrow--center">What We Do</p>
      <h2 data-split>Complete dentistry,<br>under one roof</h2>
      <p>From a routine cleaning to a full smile makeover &mdash; twelve specialities handled with the same care and the same honest pricing.</p>
    </div>

    <div class="svc-grid">
{svc_cards}
    </div>

    <div class="text-center mt-4" data-aos="fade-up">
      <a href="services.html" class="btn btn--gold">View All 12 Services {icon('arrow')}</a>
    </div>
  </div>
</section>

{dentist_section(False)}

{before_after(True)}

<!-- ============ PROCESS ============ -->
<section class="section" id="process">
  <div class="container">
    <div class="section-head section-head--center">
      <p class="eyebrow eyebrow--center">How It Works</p>
      <h2 data-split>Four steps, no surprises</h2>
    </div>
    <div class="steps">
{step_html}
    </div>
  </div>
</section>

{why_section()}

<!-- ============ GALLERY PREVIEW ============ -->
<section class="section" id="gallery-preview">
  <div class="container">
    <div class="section-head section-head--center">
      <p class="eyebrow eyebrow--center">Inside The Clinic</p>
      <h2 data-split>A space designed<br>to keep you calm</h2>
      <p>Soft lighting, quiet corners and equipment that is genuinely modern &mdash; take a look before you visit.</p>
    </div>

    <div class="grid grid--3" data-anim-group>
      <div class="media-frame media-frame--tall reveal-img"><img src="images/g2.jpg" alt="Consultation suite" loading="lazy" width="1050" height="1400"></div>
      <div class="media-frame media-frame--tall reveal-img"><img src="images/g3.jpg" alt="Sterilization zone" loading="lazy" width="1048" height="1400"></div>
      <div class="media-frame media-frame--tall reveal-img"><img src="images/g6.jpg" alt="Clinic entrance" loading="lazy" width="896" height="1195"></div>
    </div>

    <div class="text-center mt-4" data-aos="fade-up">
      <a href="gallery.html" class="btn btn--outline">Open Full Gallery {icon('arrow')}</a>
    </div>
  </div>
</section>

{testimonials_section(True)}

{cta_band()}

</main>

{footer()}
{floaty()}
{scripts()}"""

    return head("The Dental Point — Premium Multispeciality Dental Clinic in New Delhi | Dr. Pooja Gaur",
        "Premium dental care for every smile. Painless root canals, implants, smile makeovers and kids dentistry by Dr. Pooja Gaur, B.D.S. (Ex-Resident, DDUH). 9000+ patients since 2011. Open Mon–Sun.",
        "index") + body


def build_about():
    values = [("heart","Compassion first","Nervous patients are not rushed, talked over or judged. We work at your pace, always."),
              ("shield","Uncompromising hygiene","Autoclave cycles are logged, disposables are single-use, and packs are opened in front of you."),
              ("scan","Evidence, not guesswork","Digital imaging and clinical tests decide the plan &mdash; never a sales target."),
              ("wallet","Honest pricing","You are told the cost before treatment. If something can wait, we will say so.")]
    val_html = "\n".join(f"""      <article class="why-card">
        <div class="why-card__ic">{icon(ic)}</div>
        <h3>{t}</h3><p>{d}</p>
      </article>""" for ic,t,d in values)

    timeline = [("2011","The clinic opens","The Dental Point begins as a single-chair practice with one promise: explain everything, oversell nothing."),
                ("2015","Digital diagnostics","RVG digital X-ray and intraoral imaging arrive, letting patients see their own diagnosis on screen."),
                ("2019","Second operatory","A second fully equipped chair and a dedicated sterilisation zone open as the practice grows."),
                ("2024","9,000 smiles","The clinic crosses nine thousand patients treated, with a 4.1&#9733; Google rating from the community it serves.")]
    tl_html = "\n".join(f"""      <div class="step">
        <div class="step__no">{y}</div>
        <div><h4>{t}</h4><p>{d}</p></div>
      </div>""" for y,t,d in timeline)

    body = f"""<body class="page-inner">
{loader()}
{nav('about.html')}

<main>
{page_hero("About<br>The Dental Point",
  "A multispeciality dental clinic in New Delhi, led by Dr. Pooja Gaur — where careful diagnosis and plain-spoken honesty come before everything else.",
  [("index.html","Home"),(None,"About")])}

<!-- ============ STORY ============ -->
<section class="section">
  <div class="container">
    <div class="split">
      <div class="split__media">
        <div class="media-stack">
          <div class="media-stack__main reveal-img" data-zoom-img>
            <img src="images/g5.jpg" alt="The Dental Point clinic interior" loading="lazy" width="1195" height="896">
          </div>
          <div class="media-stack__sub reveal-img">
            <img src="images/g3.jpg" alt="Sterilization and equipment area" loading="lazy" width="1048" height="1400">
          </div>
          <div class="media-stack__badge" data-float="10"><b>2011</b><span>Serving Since</span></div>
        </div>
      </div>

      <div class="split__content">
        <p class="eyebrow" data-aos="luxe-blur">Our Story</p>
        <h2 data-split>Dentistry that<br>respects your time,<br>trust and money</h2>
        <div class="divider-gold"></div>
        <p class="lead" data-aos="luxe-up">
          The Dental Point was opened in 2011 with a simple frustration in mind: too many people leave a dental
          clinic unsure of what was done to them, or why.
        </p>
        <p data-aos="luxe-up" data-aos-delay="80">
          So we built the practice around the opposite habit. Every diagnosis is shown on screen. Every plan is
          itemised. Every option &mdash; including the option to wait and watch &mdash; is put on the table before a
          single instrument is picked up. Fifteen years and more than nine thousand patients later, that habit is
          still the reason most of our new patients arrive on somebody&rsquo;s recommendation rather than an advertisement.
        </p>
        <p data-aos="luxe-up" data-aos-delay="120">
          Today the clinic runs two fully equipped operatories with digital radiography, rotary endodontics and a
          dedicated sterilisation zone &mdash; open Monday through Sunday, with slots held back each day for emergencies.
        </p>

        <div class="counters mt-3" data-anim-group>
          <div class="counter"><div class="counter__num"><span data-count="9000">0</span><i>+</i></div><div class="counter__lbl">Patients</div></div>
          <div class="counter"><div class="counter__num"><span data-count="15">0</span><i>+</i></div><div class="counter__lbl">Years Experience</div></div>
          <div class="counter"><div class="counter__num"><span data-count="4.1" data-decimals="1">0</span><i>&#9733;</i></div><div class="counter__lbl">Google Rating</div></div>
        </div>
      </div>
    </div>
  </div>
</section>

{marquee()}

{dentist_section(True)}

<!-- ============ VALUES ============ -->
<section class="section section--cream">
  <div class="container">
    <div class="section-head section-head--center">
      <p class="eyebrow eyebrow--center">What We Stand For</p>
      <h2 data-split>Four things we<br>refuse to compromise</h2>
    </div>
    <div class="why-grid">
{val_html}
    </div>
  </div>
</section>

<!-- ============ TIMELINE ============ -->
<section class="section">
  <div class="container">
    <div class="section-head section-head--center">
      <p class="eyebrow eyebrow--center">Our Journey</p>
      <h2 data-split>From one chair<br>to nine thousand smiles</h2>
    </div>
    <div class="steps">
{tl_html}
    </div>
  </div>
</section>

{before_after(True)}

{testimonials_section(False)}

{cta_band("Come and see the clinic for yourself", "Book a consultation, meet Dr. Gaur, and get an honest opinion on exactly what your teeth do — and do not — need.")}

</main>

{footer()}
{floaty()}
{scripts()}"""

    return head("About Us — The Dental Point | Dr. Pooja Gaur, Multispeciality Dental Clinic Delhi",
        "Since 2011, The Dental Point has treated 9000+ patients in New Delhi. Meet Dr. Pooja Gaur, B.D.S. (Ex-Resident, DDUH) and learn what makes our care different.",
        "about") + body


def build_services():
    cards = "\n".join(svc_card(i+1,*s) for i,s in enumerate(SERVICES))
    body = f"""<body class="page-inner">
{loader()}
{nav('services.html')}

<main>
{page_hero("Our Dental<br>Services",
  "Twelve specialities, one clinic and one dentist who sees your case through from the first X-ray to the final review.",
  [("index.html","Home"),(None,"Services")])}

<!-- ============ SERVICES GRID ============ -->
<section class="section">
  <div class="container">
    <div class="section-head section-head--center">
      <p class="eyebrow eyebrow--center">Treatments</p>
      <h2 data-split>Everything your family&rsquo;s<br>teeth are likely to need</h2>
      <p>Each treatment below is performed in-house at The Dental Point using digital diagnostics and sterile, single-use protocols.</p>
    </div>

    <div class="svc-grid">
{cards}
    </div>
  </div>
</section>

{marquee()}

<!-- ============ PRICING NOTE ============ -->
<section class="section section--cream">
  <div class="container container--narrow">
    <div class="section-head section-head--center">
      <p class="eyebrow eyebrow--center">Transparent Pricing</p>
      <h2 data-split>You will know the cost<br>before we begin</h2>
      <p>Every treatment plan is itemised in writing. If a procedure can safely wait, we will tell you that too.</p>
    </div>

    <div class="grid grid--3" data-anim-group>
      <div class="info-card">
        <span class="info-card__ic">{icon('scan')}</span>
        <div><h4>Step One</h4><p>Examination &amp; X-ray</p><small>Full diagnosis with digital imaging reviewed together on screen.</small></div>
      </div>
      <div class="info-card">
        <span class="info-card__ic">{icon('wallet')}</span>
        <div><h4>Step Two</h4><p>Written Estimate</p><small>Itemised costs, priorities and alternatives &mdash; no obligation to proceed.</small></div>
      </div>
      <div class="info-card">
        <span class="info-card__ic">{icon('check')}</span>
        <div><h4>Step Three</h4><p>Your Decision</p><small>Treatment starts only after you say yes. Staged payments available.</small></div>
      </div>
    </div>

    <div class="text-center mt-4" data-aos="fade-up">
      <a href="contact.html#book" class="btn btn--gold">Get Your Treatment Plan {icon('arrow')}</a>
    </div>
  </div>
</section>

{before_after(True)}

{why_section()}

{testimonials_section(False)}

{cta_band("Not sure which treatment you need?", "That is exactly what a consultation is for. Come in, get examined, and leave with a clear plan — even if the plan is to do nothing yet.")}

</main>

{footer()}
{floaty()}
{scripts()}"""

    return head("Dental Services — Root Canal, Implants, Braces, Smile Makeover | The Dental Point Delhi",
        "12 dental specialities under one roof: checkups, cleaning, painless root canal, implants, smile makeover, braces, crowns, dentures, kids dentistry, whitening and gum treatment.",
        "services") + body


def build_gallery():
    items = "\n".join(f"""      <figure class="masonry__item" data-cat="{cat}" data-full="images/{img}" data-title="{title}" data-sub="{sub}">
        <img src="images/{img}" alt="{alt}" loading="lazy">
        <span class="masonry__zoom">{icon('zoom')}</span>
        <figcaption class="masonry__ov">
          <div class="masonry__glass"><span>{sub}</span><b>{title}</b></div>
        </figcaption>
      </figure>""" for img,cat,sub,title,alt in GALLERY)

    body = f"""<body class="page-inner">
{loader()}
{nav('gallery.html')}

<main>
{page_hero("Clinic<br>Gallery",
  "Two fully equipped operatories, a dedicated sterilisation zone and a waiting lounge designed to feel nothing like a hospital.",
  [("index.html","Home"),(None,"Gallery")])}

<!-- ============ MASONRY GALLERY ============ -->
<section class="section">
  <div class="container">

    <div class="gal-filter" data-aos="fade-up">
      <button class="is-active" data-filter="all">All</button>
      <button data-filter="clinic">Treatment Rooms</button>
      <button data-filter="interior">Interiors</button>
      <button data-filter="exterior">Exterior</button>
    </div>

    <div class="masonry" id="masonry">
{items}
    </div>

    <p class="ba__hint mt-3">Click any photograph to view it full size</p>
  </div>
</section>

{marquee()}

{before_after(True)}

<!-- ============ EQUIPMENT ============ -->
<section class="section section--cream">
  <div class="container">
    <div class="section-head section-head--center">
      <p class="eyebrow eyebrow--center">Equipment &amp; Safety</p>
      <h2 data-split>What you are looking at</h2>
      <p>The details that matter more than the decor.</p>
    </div>

    <div class="grid grid--3" data-anim-group>
      <div class="info-card"><span class="info-card__ic">{icon('scan')}</span><div><h4>Imaging</h4><p>Digital RVG X-Ray</p><small>Up to 80% less radiation than conventional film, with instant on-screen review.</small></div></div>
      <div class="info-card"><span class="info-card__ic">{icon('shield')}</span><div><h4>Sterilisation</h4><p>Class B Autoclave</p><small>Sealed, dated instrument packs opened in front of you at every appointment.</small></div></div>
      <div class="info-card"><span class="info-card__ic">{icon('micro')}</span><div><h4>Endodontics</h4><p>Rotary &amp; Apex Locator</p><small>Precise canal shaping and length measurement for single-sitting root canals.</small></div></div>
      <div class="info-card"><span class="info-card__ic">{icon('sparkle')}</span><div><h4>Hygiene</h4><p>Ultrasonic Scaler</p><small>Gentle, enamel-safe removal of tartar and stains above and below the gumline.</small></div></div>
      <div class="info-card"><span class="info-card__ic">{icon('leaf')}</span><div><h4>Disposables</h4><p>Single-Use Protocol</p><small>Gloves, suction tips, bibs, needles and burs &mdash; used once, then discarded.</small></div></div>
      <div class="info-card"><span class="info-card__ic">{icon('crown')}</span><div><h4>Lab Work</h4><p>Zirconia &amp; Metal-Free</p><small>Shade-matched crowns and bridges from certified dental laboratories.</small></div></div>
    </div>
  </div>
</section>

{testimonials_section(True)}

{cta_band("Visit us &mdash; the photos don&rsquo;t do it justice", "Walk in for a consultation, see the sterilisation protocol for yourself, and decide whether this feels like the right place for your family.")}

</main>

{footer()}
{floaty()}

<!-- ============ LIGHTBOX ============ -->
<div class="lightbox" id="lightbox" aria-hidden="true" role="dialog" aria-label="Gallery viewer">
  <button class="lb-btn lb-close" aria-label="Close">{icon('close')}</button>
  <button class="lb-btn lb-prev" aria-label="Previous image">{icon('arrowL')}</button>
  <button class="lb-btn lb-next" aria-label="Next image">{icon('arrow')}</button>
  <figure class="lightbox__fig">
    <img id="lbImg" src="" alt="">
    <figcaption class="lightbox__cap"><b id="lbSub">Clinic</b> &nbsp;&middot;&nbsp; <span id="lbTitle">The Dental Point</span></figcaption>
  </figure>
  <span class="lb-count" id="lbCount">1 / 6</span>
</div>

{scripts('<script src="js/gallery.js"></script>')}"""

    return head("Clinic Gallery — The Dental Point | Modern Dental Clinic Photos, New Delhi",
        "Take a look inside The Dental Point: two equipped operatories, digital X-ray, Class B autoclave sterilisation and a calm patient lounge in New Delhi.",
        "gallery") + body


def build_faq():
    cat_labels = [("all","All"),("appointments","Appointments"),("root-canal","Root Canal"),
                  ("kids","Kids Dentistry"),("emergency","Emergency"),("payments","Payments")]
    cats = "\n      ".join(
        f'<button class="{"is-active" if c=="all" else ""}" data-cat="{c}">{l}</button>'
        for c,l in cat_labels)

    items = []
    for i,(cat,q,a) in enumerate(FAQS):
        a = a.format(wa=WA, phone=PHONE)
        items.append(f"""      <div class="faq-item" id="faq-{i+1}" data-cat="{cat}"{' data-open="true"' if i==0 else ''}>
        <button class="faq-q">
          <span>{q}</span>
          <span class="faq-ic" aria-hidden="true"></span>
        </button>
        <div class="faq-a"><div class="faq-a__in"><p>{a}</p></div></div>
      </div>""")
    faq_html = "\n".join(items)

    body = f"""<body class="page-inner">
{loader()}
{nav('faq.html')}

<main>
{page_hero("Frequently Asked<br>Questions",
  "Straight answers about appointments, root canals, children's dentistry, emergencies and payments — no jargon.",
  [("index.html","Home"),(None,"FAQ")])}

<!-- ============ FAQ ============ -->
<section class="section">
  <div class="container">
    <div class="faq-wrap">

      <div class="faq-cats" data-aos="fade-up">
      {cats}
      </div>

      <div class="faq-list" id="faqList" data-single="true">
{faq_html}
      </div>

      <div class="text-center mt-4" data-aos="fade-up">
        <p class="lead mb-3">Still have a question that is not answered here?</p>
        <div class="flex-actions" style="justify-content:center">
          <a href="https://wa.me/{WA}" target="_blank" rel="noopener" class="btn btn--gold">{icon('wa')} Ask on WhatsApp</a>
          <a href="tel:+91{PHONE}" class="btn btn--outline">{icon('phone')} Call {PHONE}</a>
        </div>
      </div>

    </div>
  </div>
</section>

{marquee()}

<!-- ============ QUICK HELP ============ -->
<section class="section section--cream">
  <div class="container">
    <div class="section-head section-head--center">
      <p class="eyebrow eyebrow--center">Quick Help</p>
      <h2 data-split>In pain right now?</h2>
      <p>Do these three things while you make your way to the clinic.</p>
    </div>

    <div class="grid grid--3" data-anim-group>
      <div class="info-card"><span class="info-card__ic">{icon('phone')}</span><div><h4>First</h4><p><a href="tel:+91{PHONE}">Call {PHONE}</a></p><small>Tell us what happened. Emergency cases are prioritised the same day wherever possible.</small></div></div>
      <div class="info-card"><span class="info-card__ic">{icon('leaf')}</span><div><h4>Second</h4><p>Warm Salt Rinse</p><small>Half a teaspoon of salt in warm water. Rinse gently &mdash; do not swish hard around a fresh injury.</small></div></div>
      <div class="info-card"><span class="info-card__ic">{icon('shield')}</span><div><h4>Third</h4><p>Cold Compress</p><small>Ice wrapped in cloth on the outside of the cheek, 10 minutes on and 10 minutes off, to control swelling.</small></div></div>
    </div>
  </div>
</section>

{testimonials_section(True)}

{cta_band("Your question deserves a real answer", "Book a consultation and get a considered, unhurried opinion from Dr. Gaur — in person, with your X-rays in front of you.")}

</main>

{footer()}
{floaty()}
{scripts('<script src="js/faq.js"></script>')}"""

    return head("FAQ — Appointments, Root Canal, Kids Dentistry, Emergencies | The Dental Point",
        "Answers to the questions patients ask most: is a root canal painful, when should a child first see a dentist, what counts as a dental emergency, and how payments work.",
        "faq") + body


def build_contact():
    hours = [("Monday","0","10:00 AM – 8:00 PM"),("Tuesday","1","10:00 AM – 8:00 PM"),
             ("Wednesday","2","10:00 AM – 8:00 PM"),("Thursday","3","10:00 AM – 8:00 PM"),
             ("Friday","4","10:00 AM – 8:00 PM"),("Saturday","5","10:00 AM – 8:00 PM"),
             ("Sunday","6","10:00 AM – 2:00 PM")]
    daymap = {"Monday":"1","Tuesday":"2","Wednesday":"3","Thursday":"4","Friday":"5","Saturday":"6","Sunday":"0"}
    hours_html = "\n".join(
        f'        <div class="hours-row" data-day="{daymap[d]}"><b>{d}</b><span>{t}</span></div>'
        for d,_,t in hours)

    opts = "\n            ".join(
        f'<option value="{re.sub("&amp;","and",n)}">{n}</option>' for _,n,_,_,_ in SERVICES)

    body = f"""<body class="page-inner">
{loader()}
{nav('contact.html')}

<main>
{page_hero("Book Your<br>Appointment",
  "Call, WhatsApp or send the form below. We reply quickly, and emergency cases are always prioritised.",
  [("index.html","Home"),(None,"Contact")])}

<!-- ============ CONTACT ============ -->
<section class="section" id="book">
  <div class="container">
    <div class="contact-grid">

      <div class="contact-info">
        <p class="eyebrow" data-aos="luxe-blur">Get In Touch</p>
        <h2 data-split>We are open<br>every single day</h2>
        <div class="divider-gold"></div>
        <p class="lead mb-3" data-aos="luxe-up">
          The fastest way to reach us is WhatsApp &mdash; send your name and the problem, and we will suggest a slot.
        </p>

        <div class="info-stack">
          <a class="info-card" href="https://wa.me/{WA}?text=Hello%20The%20Dental%20Point%2C%20I%27d%20like%20to%20book%20an%20appointment." target="_blank" rel="noopener">
            <span class="info-card__ic">{icon('wa')}</span>
            <div><h4>WhatsApp</h4><p>{PHONE}</p><small>Usually answered within the hour during clinic time.</small></div>
          </a>

          <a class="info-card" href="tel:+91{PHONE}">
            <span class="info-card__ic">{icon('siren')}</span>
            <div><h4>Call in Case of Emergency</h4><p>{PHONE}</p><small>Severe pain, swelling or trauma &mdash; call, do not wait for a reply.</small></div>
          </a>

          <a class="info-card" href="tel:+91{CLINIC_PHONE}">
            <span class="info-card__ic">{icon('phone')}</span>
            <div><h4>Clinic Reception</h4><p>{CLINIC_PHONE}</p><small>For appointments, reports and general queries.</small></div>
          </a>

          <a class="info-card" href="{MAPS}" target="_blank" rel="noopener">
            <span class="info-card__ic">{icon('pin')}</span>
            <div><h4>Clinic Address</h4><p>The Dental Point</p><small>Multispeciality Dental Clinic, New Delhi &mdash; 110017. Tap for directions.</small></div>
          </a>

          <div class="info-card">
            <span class="info-card__ic">{icon('clock')}</span>
            <div style="width:100%">
              <h4>Working Hours</h4>
              <div class="hours-table">
{hours_html}
              </div>
            </div>
          </div>
        </div>
      </div>

      <div class="contact-form" data-aos="luxe-scale">
        <form class="form-card" data-tdp-form novalidate>
          <h3>Request an Appointment</h3>
          <p>Fill this in and we will confirm your slot on WhatsApp. Fields marked with a star are required.</p>

          <div class="form-success">
            {icon('check')}
            <span><b>Thank you!</b> Your request has been prepared &mdash; confirm it in the WhatsApp window that just opened, or call us directly.</span>
          </div>

          <div class="form-row">
            <div class="field">
              <label for="cf-name">Your Name *</label>
              <input type="text" id="cf-name" name="name" placeholder="e.g. Ananya Sharma" autocomplete="name" required>
              <span class="field__err">Please enter your full name.</span>
            </div>
            <div class="field">
              <label for="cf-phone">Phone Number *</label>
              <input type="tel" id="cf-phone" name="phone" placeholder="10-digit mobile number" autocomplete="tel" inputmode="numeric" required>
              <span class="field__err">Please enter a valid 10-digit mobile number.</span>
            </div>
          </div>

          <div class="field">
            <label for="cf-service">Treatment Needed</label>
            <select id="cf-service" name="service">
              <option value="">Not sure &mdash; please advise</option>
            {opts}
              <option value="Emergency / Severe Pain">Emergency / Severe Pain</option>
            </select>
          </div>

          <div class="field">
            <label for="cf-message">How Can We Help? *</label>
            <textarea id="cf-message" name="message" placeholder="Tell us briefly what is troubling you, and a day or time that suits you." required></textarea>
            <span class="field__err">Please tell us briefly how we can help.</span>
          </div>

          <button type="submit" class="btn btn--gold btn--wide">Book Appointment {icon('arrow')}</button>
          <p class="form-note">Your details are used only to contact you about this appointment.</p>
        </form>
      </div>

    </div>
  </div>
</section>

<!-- ============ MAP ============ -->
<section class="section section--cream section--tight">
  <div class="container">
    <div class="section-head section-head--center">
      <p class="eyebrow eyebrow--center">Find Us</p>
      <h2 data-split>Easy to reach,<br>easy to park</h2>
    </div>

    <div class="map-wrap" data-aos="luxe-scale">
      <iframe src="{MAP_EMBED}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"
              title="The Dental Point location on Google Maps" allowfullscreen></iframe>
      <div class="map-pill">
        {icon('pin')}
        <div><b>The Dental Point</b><span>Multispeciality Dental Clinic, New Delhi</span></div>
      </div>
    </div>

    <div class="text-center mt-3" data-aos="fade-up">
      <a href="{MAPS}" target="_blank" rel="noopener" class="btn btn--outline">Open in Google Maps {icon('arrow')}</a>
    </div>
  </div>
</section>

{marquee()}

{testimonials_section(True)}

{cta_band("Prefer to just talk to someone?", "Call the clinic and speak to us directly. We would rather answer your question honestly on the phone than have you worry about it all week.")}

</main>

{footer()}
{floaty()}
{scripts()}"""

    return head("Contact & Book Appointment — The Dental Point | Dental Clinic New Delhi",
        "Book your dental appointment at The Dental Point, New Delhi. WhatsApp or call 8076690131. Open Monday to Sunday with same-day emergency slots.",
        "contact") + body


# ================================================================ WRITE
pages = {
 "index.html": build_index(),
 "about.html": build_about(),
 "services.html": build_services(),
 "gallery.html": build_gallery(),
 "faq.html": build_faq(),
 "contact.html": build_contact(),
}

for name, html in pages.items():
    with open(os.path.join(ROOT, name), "w", encoding="utf-8") as f:
        f.write(html)
    print("wrote", name, len(html), "bytes")
