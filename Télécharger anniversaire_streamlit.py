import base64
import html
import smtplib
from email.message import EmailMessage
from pathlib import Path

import streamlit as st

st.set_page_config(page_title="Surprise anniversaire", page_icon="🎂", layout="wide", initial_sidebar_state="collapsed")

DESTINATAIRE = "arthur.izabelle01@gmail.com"
VILLES = {
    "Prague": ("prague.jpg", "https://images.unsplash.com/photo-1541849546-216549ae216d?w=900&fit=crop"),
    "Berlin": ("berlin.jpg", "https://images.unsplash.com/photo-1560969184-10fe8719e047?w=900&fit=crop"),
    "Madrid": ("madrid.jpg", "https://images.unsplash.com/photo-1543783207-ec64e4d95325?w=900&fit=crop"),
    "Venise": ("venise.jpg", "https://images.unsplash.com/photo-1514890547357-a9ee288728e0?w=900&fit=crop"),
}


def image(ville):
    fichier, secours = VILLES[ville]
    path = Path(__file__).parent / fichier
    if path.is_file():
        mime = "png" if path.suffix.lower() == ".png" else "jpeg"
        return f"data:image/{mime};base64," + base64.b64encode(path.read_bytes()).decode("ascii")
    return secours


def avancer(numero):
    st.session_state.etape = numero
    st.rerun()


def envoyer_resultat(ville):
    # Le mot de passe n'est jamais stocke dans le code ni sur GitHub.
    expediteur = st.secrets["GMAIL_ADDRESS"]
    mdp_application = st.secrets["GMAIL_APP_PASSWORD"].replace(" ", "")
    message = EmailMessage()
    message["From"] = expediteur
    message["To"] = DESTINATAIRE
    message["Subject"] = "Surprise anniversaire : destination choisie"
    message.set_content(
        "La destination choisie pour le cadeau d'anniversaire est : " + ville + "\n\n"
        "Cadeau : voyage de 3 jours avec la personne de son choix.\n"
    )
    with smtplib.SMTP_SSL("smtp.gmail.com", 465, timeout=15) as smtp:
        smtp.login(expediteur, mdp_application)
        smtp.send_message(message)


st.markdown("""<style>
[data-testid="stSidebar"], [data-testid="stHeader"], footer {display:none!important}
.stApp {background:radial-gradient(circle at top,#fff8f4,#ffedf2 65%,#ffe0e9)}
.block-container {max-width:1050px;padding-top:3.5rem;padding-bottom:3rem}
.centre {text-align:center;margin:7vh auto 2rem}
.grand {font-size:clamp(2.5rem,7vw,5rem);font-weight:850;line-height:1.15;color:#a43c66}
.sous {font-size:clamp(1.3rem,3vw,2.1rem);margin-top:2rem;color:#a43c66;font-weight:550}
.indication {text-align:center;color:#9d4267;font-size:1.2rem}
div[data-testid="stButton"] button {width:100%;min-height:72px;border:0!important;border-radius:60px!important;background:#c8497e!important;color:#fff!important;font-size:clamp(1.25rem,3vw,1.65rem)!important;font-weight:800!important;padding:1rem 1.5rem!important}
div[data-testid="stButton"] button * {color:#fff!important}
div[data-testid="stFormSubmitButton"] button {min-height:65px;width:100%;border-radius:50px!important;background:#c8497e!important;color:#fff!important;font-size:1.35rem!important;font-weight:800!important;border:0!important}
div[data-testid="stFormSubmitButton"] button * {color:#fff!important}
.grille {position:relative;display:grid;grid-template-columns:1fr 1fr;gap:18px;max-width:850px;margin:3.2rem auto 0}
.ville {height:205px;border-radius:22px;overflow:hidden;position:relative;border:4px solid white;box-shadow:0 9px 26px #a94b6b44;transition:transform .2s;text-decoration:none!important}
.ville:hover,.ville:focus-visible {transform:scale(1.02);outline:3px solid #bc4679}
.ville img {height:100%;width:100%;object-fit:cover;display:block}
.ville span {position:absolute;bottom:0;left:0;right:0;background:linear-gradient(transparent,#311521df);color:white;text-align:center;padding:25px 0 12px;font-size:1.5rem;font-weight:800}
.choisis {position:absolute;top:50%;left:50%;transform:translate(-50%,-50%);background:#ffedf5;border:5px solid white;border-radius:70px;padding:13px 30px;color:#a33264;font-size:2rem;font-weight:900;white-space:nowrap;pointer-events:none;z-index:1}
.libre {grid-column:1/-1;display:flex;flex-direction:column;align-items:center;justify-content:center;height:120px;background:linear-gradient(135deg,#cb5d8b,#e99c8f);color:white!important;text-align:center;text-decoration:none!important;border-radius:22px;border:4px solid white;box-shadow:0 9px 26px #a94b6b44;transition:transform .2s}
.libre:hover,.libre:focus-visible {transform:scale(1.015);outline:3px solid #bc4679}
.libre strong {font-size:1.55rem}.libre small {font-size:1rem;color:white}
.recompense {background:#ffffffbb;border-radius:28px;padding:3rem 1rem;margin:5vh auto;max-width:900px;box-shadow:0 12px 40px #b95f8535;text-align:center}
.confetti {position:fixed;z-index:10;top:-12px;height:12px;width:9px;pointer-events:none;animation:chute linear infinite}
@keyframes chute {to{transform:translateY(110vh) rotate(950deg)}}
@media(max-width:600px){.block-container{padding-top:2rem}.centre{margin:6vh auto 2rem}.grille{gap:9px;margin-top:4rem}.ville{height:145px;border-radius:14px}.ville span{font-size:1.1rem}.choisis{top:-26px;font-size:1.6rem;padding:7px 20px;border-width:3px}.libre{height:110px}.libre strong{font-size:1.25rem}}
</style>""", unsafe_allow_html=True)


def confettis():
    couleurs = ["#f5577e", "#e8ac32", "#9575cb", "#43adad"]
    st.markdown("".join(
        f'<i class="confetti" style="left:{(i*37)%100}%;background:{couleurs[i%4]};animation-duration:{5+i%6}s;animation-delay:-{i%9}s"></i>'
        for i in range(38)
    ), unsafe_allow_html=True)


def bouton_centre(texte, cle, numero):
    _, centre, _ = st.columns([1, 2.5, 1])
    with centre:
        if st.button(texte, key=cle, use_container_width=True):
            avancer(numero)


if "etape" not in st.session_state:
    st.session_state.etape = 1

selection = st.query_params.get("destination", "")
if selection in VILLES:
    st.session_state.ville = selection
    st.session_state.etape = 4
elif selection == "Libre":
    st.session_state.etape = 5

if st.session_state.etape == 1:
    confettis()
    st.balloons()
    st.markdown('<div class="centre"><div class="grand">🎂 Bon anniversaire<br>mon Doudou !</div><div class="sous">🎈 🎁 🥳</div></div>', unsafe_allow_html=True)
    bouton_centre("Suivant →", "suivant", 2)

elif st.session_state.etape == 2:
    confettis()
    st.markdown('<div class="centre"><div class="grand">🎁 Une surprise pour toi…</div><div class="sous">Pour ton anniversaire, tu as le droit à une surprise !</div></div>', unsafe_allow_html=True)
    bouton_centre("Découvrir ✨", "decouvrir", 3)

elif st.session_state.etape == 3:
    st.markdown('<p class="indication">Clique sur la destination qui te fait le plus envie ✈️</p>', unsafe_allow_html=True)
    cartes = []
    for ville in ("Prague", "Berlin", "Madrid", "Venise"):
        nom = html.escape(ville, quote=True)
        src = html.escape(image(ville), quote=True)
        cartes.append(f'<a class="ville" href="?destination={nom}" target="_self" aria-label="Choisir {nom}"><img src="{src}" alt="Vue de {nom}"><span>{nom}</span></a>')
    cartes.append('<a class="libre" href="?destination=Libre" target="_self" aria-label="Choisir une destination libre"><strong>🌍 Destination aux choix</strong><small>Une autre ville de ton choix</small></a>')
    st.markdown('<div class="grille">' + ''.join(cartes) + '<div class="choisis">Choisis ✨</div></div>', unsafe_allow_html=True)

elif st.session_state.etape == 5:
    st.markdown('<div class="centre"><div class="grand">🌍 Une autre ville de ton choix</div><div class="sous">Quelle ville te ferait rêver ? ✈️</div></div>', unsafe_allow_html=True)
    _, centre, _ = st.columns([1, 3, 1])
    with centre:
        with st.form("form_ville"):
            ville_saisie = st.text_input("Entre le nom de la ville", placeholder="Exemple : Rome", max_chars=70)
            envoyer = st.form_submit_button("Valider ma destination ✈️", use_container_width=True)
        if envoyer:
            ville_saisie = " ".join(ville_saisie.split())
            if not ville_saisie:
                st.error("Écris d'abord le nom d'une ville 😊")
            else:
                st.session_state.ville = ville_saisie
                st.query_params.clear()
                avancer(4)

elif st.session_state.etape == 4:
    confettis()
    st.balloons()
    ville = st.session_state.get("ville", "")
    st.markdown(f'<div class="recompense"><div class="grand">🎉 Bravo ! 🎉</div><div class="sous">Tu as gagné un voyage de <b>3 jours</b> avec la personne de ton choix <b>à {html.escape(ville)}</b> !</div><div class="sous">✈️ 🎊 🧳</div></div>', unsafe_allow_html=True)
    # Envoi une seule fois par choix dans cette session navigateur, sans bouton 'Recommencer'.
    if ville and st.session_state.get("envoi_pour") != ville:
        st.session_state.envoi_pour = ville
        try:
            envoyer_resultat(ville)
            st.session_state.envoi_statut = "envoye"
        except Exception:
            st.session_state.envoi_statut = "echec"
    if st.session_state.get("envoi_statut") == "envoye":
        st.caption("✉️ Destination transmise !")
    else:
        st.warning("Le choix est enregistré sur cette page, mais l'envoi par mail n'a pas abouti. Vérifie les paramètres d'envoi.")
