import streamlit as st
from pathlib import Path
import base64
import html

st.set_page_config(page_title="Anniversaire de mon Doudou", page_icon="🎂", layout="wide")

# Ajoute prague.jpg, berlin.jpg, madrid.jpg, venise.jpg à côté de ce script pour utiliser tes photos.
VILLES = {
    "Prague": ("prague.jpg", "https://images.unsplash.com/photo-1541849546-216549ae216d?w=900&fit=crop"),
    "Berlin": ("berlin.jpg", "https://images.unsplash.com/photo-1560969184-10fe8719e047?w=900&fit=crop"),
    "Madrid": ("madrid.jpg", "https://images.unsplash.com/photo-1543783207-ec64e4d95325?w=900&fit=crop"),
    "Venise": ("venise.jpg", "https://images.unsplash.com/photo-1514890547357-a9ee288728e0?w=900&fit=crop"),
}

def image(ville):
    fichier, url = VILLES[ville]
    p = Path(__file__).parent / fichier
    if p.exists():
        return "data:image/jpeg;base64," + base64.b64encode(p.read_bytes()).decode("ascii")
    return url

def avancer(numero):
    st.session_state.etape = numero
    st.rerun()

st.markdown("""<style>
[data-testid='stSidebar'], [data-testid='stHeader'], footer {display:none}
.stApp {background:radial-gradient(circle at top,#fffaf4,#ffecf2 65%,#ffe0ed);}
.block-container {max-width:1000px;padding-top:4rem}
h1, h2, p {text-align:center!important;color:#9d3864!important}
.centre {text-align:center;margin:8vh 0 2rem}
.grand {font-size:clamp(2.5rem,7vw,5rem);font-weight:850;line-height:1.15}
.sous {font-size:clamp(1.3rem,3vw,2.2rem);margin-top:2rem;font-weight:550}
[data-testid='stButton'] {display:flex;justify-content:center}
.stButton button {border:0;border-radius:40px;background:#c8497e;color:white;font-size:1.2rem;padding:.7rem 2.5rem}
.stButton button:hover {background:#aa3468;color:white;border:0}
.grille {position:relative;display:grid;grid-template-columns:1fr 1fr;gap:18px;max-width:850px;margin:3rem auto 0}
.ville {height:220px;border-radius:22px;overflow:hidden;position:relative;border:4px solid white;box-shadow:0 9px 26px #a94b6b44;transition:transform .2s}
.ville:hover,.ville:focus-visible {transform:scale(1.025);outline:3px solid #bc4679}
.ville img {height:100%;width:100%;object-fit:cover;display:block}
.ville span {position:absolute;bottom:0;left:0;right:0;background:linear-gradient(transparent,#311521dc);color:white;text-align:center;padding:25px 0 10px;font-size:1.5rem;font-weight:800}
.choisis {position:absolute;top:50%;left:50%;transform:translate(-50%,-50%);background:#ffedf5;border:5px solid white;border-radius:70px;padding:13px 30px;color:#a33264;font-size:2rem;font-weight:900;white-space:nowrap;pointer-events:none}
.recompense {background:#ffffffaa;border-radius:28px;padding:3rem 1rem;margin:5vh 0;box-shadow:0 12px 40px #b95f8535}
.confetti {position:fixed;z-index:10;top:-12px;height:12px;width:9px;pointer-events:none;animation:chute linear infinite}
@keyframes chute{to{transform:translateY(110vh) rotate(950deg)}}
@media(max-width:600px){.grille{gap:9px;margin-top:4rem}.ville{height:155px;border-radius:14px}.ville span{font-size:1.1rem}.choisis{top:-26px;font-size:1.6rem;padding:7px 20px;border-width:3px}}
</style>""",unsafe_allow_html=True)

def confettis():
    colors = ["#f5577e", "#e8ac32", "#9575cb", "#43adad"]
    tags = []
    for i in range(40):
        tags.append(f'<i class="confetti" style="left:{(i*37)%100}%;background:{colors[i%4]};animation-duration:{5+i%6}s;animation-delay:-{i%9}s"></i>')
    st.markdown("".join(tags),unsafe_allow_html=True)

if "etape" not in st.session_state:
    st.session_state.etape = 1
selection = st.query_params.get("destination", "")
if selection in VILLES:
    st.session_state.ville = selection
    st.session_state.etape = 4

if st.session_state.etape == 1:
    confettis()
    st.balloons()
    st.markdown('<div class="centre"><div class="grand" style="color:#a53e6a">🎂 Bon anniversaire<br>mon Doudou ! 💖</div><div class="sous" style="color:#a53e6a">🎈 🎁 🥳</div></div>',unsafe_allow_html=True)
    if st.button("Suivant 💕"):
        avancer(2)
elif st.session_state.etape == 2:
    confettis()
    st.markdown('<div class="centre"><div class="grand" style="color:#a53e6a">🎁 Une surprise pour toi…</div><div class="sous" style="color:#a53e6a">Pour ton anniversaire, tu as le droit à une surprise 💝</div></div>',unsafe_allow_html=True)
    if st.button("Découvrir ✨"):
        avancer(3)
elif st.session_state.etape == 3:
    st.markdown('<p>💕 Clique sur la photo de la ville que tu préfères ! 💕</p>',unsafe_allow_html=True)
    cartes = []
    for ville in ("Prague", "Berlin", "Madrid", "Venise"):
        cartes.append(f'<a class="ville" href="?destination={ville}" target="_self" aria-label="Choisir {ville}"><img src="{html.escape(image(ville),quote=True)}" alt="{ville}"><span>{ville}</span></a>')
    st.markdown('<div class="grille">'+''.join(cartes)+'<div class="choisis">Choisis 💖</div></div>',unsafe_allow_html=True)
elif st.session_state.etape == 4:
    confettis()
    st.balloons()
    ville = html.escape(st.session_state.ville)
    st.markdown(f'<div class="recompense"><div class="grand" style="text-align:center;color:#a53e6a">🎉 Bien joué ! 🎉</div><div class="sous" style="text-align:center;color:#a53e6a">Tu as gagné un voyage de <b>3 jours</b> avec la personne de ton choix à <b>{ville}</b> !</div><div class="sous" style="text-align:center">✈️ 🎊 💕</div></div>',unsafe_allow_html=True)
    if st.button("Recommencer 💝"):
        st.query_params.clear()
        st.session_state.pop("ville",None)
        avancer(1)
