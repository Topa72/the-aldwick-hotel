"""Build the EmailJS templates: a bottle drawn with email-safe tables (rows of growing width for the
neck and shoulders, a horizontal gradient for the glass's roundness, flat colours where gradients are
not supported), carrying a wine label that holds the message. Run: python3 emails/build-emails.py"""
import math, pathlib

HERE = pathlib.Path(__file__).parent
W = 420  # widest point of the bottle, in pixels; every width below is a share of it


def glass(dark, mid, light, flat):
    # Light falls from the left: a bright streak, then the glass turning away into shadow.
    return (f"background-color:{flat};background-image:linear-gradient(90deg,{dark} 0%,{mid} 14%,{light} 21%,"
            f"{mid} 28%,{flat} 55%,{mid} 80%,{dark} 100%);")


def row(width, height, style, radius=""):
    pct = width / W * 100
    return (f'<table role="presentation" align="center" cellpadding="0" cellspacing="0" border="0" '
            f'style="width:{pct:.1f}%;margin:0 auto;"><tr><td style="height:{height}px;line-height:{height}px;'
            f'font-size:0;{style}{radius}">&nbsp;</td></tr></table>')


def bottle(label, glass_style, capsule_style, ring):
    rows = []
    # Capsule: a rounded top, its body, then the ring where it meets the glass.
    rows.append(row(54, 8, capsule_style, "border-radius:7px 7px 0 0;"))
    rows.append(row(56, 50, capsule_style))
    rows.append(row(60, 6, f"background-color:{ring};"))
    # Neck, widening slightly towards the shoulders.
    for i in range(5):
        rows.append(row(56 + i * 1.6, 14, glass_style))
    # Shoulders: a long Burgundy slope, from the neck out to the body, in 2-pixel steps so it reads as
    # a curve.
    steps = 80
    for i in range(1, steps + 1):
        t = i / steps
        w = 64 + (W - 64) * (math.sin(t * math.pi / 2) ** 1.6)
        rows.append(row(w, 2, glass_style))
    body = (f'<table role="presentation" align="center" cellpadding="0" cellspacing="0" border="0" '
            f'style="width:100%;margin:0 auto;"><tr><td style="{glass_style}padding:26px 26px 40px;">'
            f'{label}</td></tr></table>')
    # Heel: the base rounds off.
    heel = row(W, 14, glass_style, "border-radius:0 0 22px 22px;")
    shadow = ('<table role="presentation" align="center" cellpadding="0" cellspacing="0" border="0" style="width:84%;'
              'margin:0 auto;"><tr><td style="height:18px;line-height:18px;font-size:0;background-image:radial-gradient('
              'ellipse at center,rgba(0,0,0,0.35) 0%,rgba(0,0,0,0) 70%);">&nbsp;</td></tr></table>')
    return (f'<table role="presentation" cellpadding="0" cellspacing="0" border="0" style="width:100%;max-width:{W}px;'
            f'margin:0 auto;"><tr><td>{"".join(rows)}{body}{heel}{shadow}</td></tr></table>')


def label(inner, frame_outer, frame_inner):
    return (f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background:#f3ecdc;'
            f'box-shadow:0 2px 6px rgba(0,0,0,0.35);"><tr><td style="padding:8px;">'
            f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="border:1px solid {frame_outer};">'
            f'<tr><td style="padding:4px;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" '
            f'style="border:1px solid {frame_inner};"><tr><td align="center" style="padding:26px 22px 24px;'
            f'font-family:Georgia,\'Times New Roman\',serif;color:#2a241c;">{inner}</td></tr></table></td></tr></table>'
            f'</td></tr></table>')


RULE = '<div style="width:46px;height:1px;background:#c9a55a;margin:18px auto;"></div>'
SMALL = "font-family:Arial,Helvetica,sans-serif;"

notify_label = label(f"""
<div style="font-size:30px;font-style:italic;color:#551c25;line-height:1;">Vignoble Dauny</div>
<div style="{SMALL}font-size:10px;letter-spacing:4px;color:#8a6a2e;margin-top:10px;">SANCERRE · CHAMPTIN</div>
{RULE}
<div style="{SMALL}font-size:11px;letter-spacing:4px;color:#551c25;">NOUVEAU MESSAGE</div>
<div style="font-size:26px;font-style:italic;margin-top:8px;line-height:1.15;">{{{{prenom}}}} {{{{nom}}}}</div>
<table role="presentation" cellpadding="0" cellspacing="0" border="0" style="margin:20px auto 0;{SMALL}font-size:13px;color:#2a241c;">
  <tr><td style="padding:3px 10px;color:#8a6a2e;letter-spacing:2px;font-size:10px;text-align:right;">E-MAIL</td>
      <td style="padding:3px 10px;text-align:left;"><a href="mailto:{{{{email}}}}" style="color:#551c25;text-decoration:none;">{{{{email}}}}</a></td></tr>
  <tr><td style="padding:3px 10px;color:#8a6a2e;letter-spacing:2px;font-size:10px;text-align:right;">TÉLÉPHONE</td>
      <td style="padding:3px 10px;text-align:left;">{{{{telephone}}}}</td></tr>
</table>
{RULE}
<div style="font-size:16px;line-height:1.6;text-align:left;white-space:pre-line;">{{{{message}}}}</div>
<div style="{SMALL}font-size:9px;letter-spacing:3px;color:#8a6a2e;margin-top:24px;">REÇU DEPUIS VIGNOBLEDAUNY.FR · RÉPONDEZ DIRECTEMENT À CET E-MAIL</div>
""", "#551c25", "#c9a55a")

reply_label = label(f"""
<div style="font-size:30px;font-style:italic;color:#551c25;line-height:1;">Vignoble Dauny</div>
<div style="{SMALL}font-size:10px;letter-spacing:4px;color:#8a6a2e;margin-top:10px;">SANCERRE · BIO DEPUIS 1964</div>
{RULE}
<div style="{SMALL}font-size:11px;letter-spacing:4px;color:#551c25;">CUVÉE SPÉCIALE</div>
<div style="font-size:30px;font-style:italic;margin-top:6px;line-height:1.1;">Merci {{{{prenom}}}}</div>
<p style="font-size:16px;line-height:1.6;margin:18px 0 0;">Votre message est bien arrivé au domaine.<br>Nous vous répondons au plus vite, en général sous 48&nbsp;heures.</p>
<div style="width:46px;height:1px;background:#c9a55a;margin:22px auto 14px;"></div>
<div style="{SMALL}font-size:10px;letter-spacing:3px;color:#8a6a2e;">VOTRE MESSAGE</div>
<div style="font-size:14px;font-style:italic;line-height:1.55;color:#5a5045;margin-top:8px;text-align:left;white-space:pre-line;">{{{{message}}}}</div>
<div style="width:46px;height:1px;background:#c9a55a;margin:22px auto;"></div>
<div style="{SMALL}font-size:12px;line-height:1.8;color:#2a241c;">Dégustation gratuite du lundi au samedi<br>Champtin, 8 rue Corbossier · 18300 Crézancy-en-Sancerre<br>
<a href="tel:+33248790575" style="color:#551c25;text-decoration:none;font-weight:bold;">02 48 79 05 75</a></div>
<table role="presentation" cellpadding="0" cellspacing="0" border="0" style="margin:20px auto 0;"><tr><td style="background:#551c25;">
<a href="https://www.vignobledauny.fr/nos-vins.html" style="display:inline-block;padding:12px 24px;{SMALL}font-size:11px;letter-spacing:3px;color:#f3ecdc;text-decoration:none;">DÉCOUVRIR NOS VINS</a></td></tr></table>
<div style="{SMALL}font-size:9px;letter-spacing:3px;color:#8a6a2e;margin-top:24px;">MIS EN BOUTEILLE À LA PROPRIÉTÉ</div>
""", "#c9a55a", "#c9a55a")

GREEN = glass("#141d0e", "#34482a", "#7f9a5e", "#2b3a1f")
WINE = glass("#22070d", "#5e1a28", "#a0566a", "#551c25")
CAP_DARK = ("background-color:#551c25;background-image:linear-gradient(90deg,#2a0a10 0%,#6e2433 18%,#a8586b 26%,"
            "#6e2433 36%,#551c25 65%,#2a0a10 100%);")
CAP_GOLD = ("background-color:#c9a55a;background-image:linear-gradient(90deg,#7a5d22 0%,#c9a55a 18%,#f3dc94 26%,"
            "#c9a55a 36%,#b08a3e 65%,#6e521c 100%);")


def page(bg, comment, content, footer=""):
    return (f"<!--\n{comment}\n-->\n"
            f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background:{bg};margin:0;padding:0;">'
            f'<tr><td align="center" style="padding:36px 12px;">{content}{footer}</td></tr></table>\n')


(HERE / "emailjs-message-recu.html").write_text(page("#13181f", """  EmailJS · modèle « Message reçu », envoyé au domaine.
  Variables (noms des champs du formulaire du site) : {{prenom}} {{nom}} {{email}} {{telephone}} {{message}}
  Dans EmailJS : Email Templates → Content → bouton « Code » (</>) → coller tout ce fichier.
  Sujet conseillé : Nouveau message de {{prenom}} {{nom}} · Vignoble Dauny
  Reply To : {{email}}
  Fichier généré par emails/build-emails.py""", bottle(notify_label, GREEN, CAP_DARK, "#3a1219")), encoding="utf-8")

(HERE / "emailjs-reponse-visiteur.html").write_text(page("#f6f1e7", """  EmailJS · modèle « Accusé de réception », envoyé au visiteur (onglet Auto-Reply).
  Variables : {{prenom}} {{message}}
  Dans EmailJS : Email Templates → onglet Auto-Reply → Content → bouton « Code » (</>) → coller tout ce fichier.
  Sujet conseillé : Merci {{prenom}}, votre message est bien arrivé · Vignoble Dauny
  To Email : {{email}}
  Fichier généré par emails/build-emails.py""", bottle(reply_label, WINE, CAP_GOLD, "#8a6a2e"),
  f'<div style="{SMALL}font-size:10px;color:#8a7f70;margin-top:16px;">L\'abus d\'alcool est dangereux pour la santé, à consommer avec modération.</div>'),
  encoding="utf-8")
print("ok")
