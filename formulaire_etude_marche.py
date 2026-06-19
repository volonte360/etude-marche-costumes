import streamlit as st
import pandas as pd
from datetime import datetime
from pathlib import Path
import io

FICHIER_REPONSES = Path("reponses_etude_marche.xlsx")

st.set_page_config(page_title="Etude de marche - Location de costumes", page_icon=":necktie:", layout="centered")

COLONNES = [
    "horodatage", "statut", "secteur", "plateau", "frequence", "possede",
    "frein_cout", "besoin_ponctuel", "interet", "occasion", "duree",
    "prix_jour", "prix_mois", "garantie", "hesitation", "rassurance", "whatsapp",
]


def charger_reponses() -> pd.DataFrame:
    if FICHIER_REPONSES.exists():
        return pd.read_excel(FICHIER_REPONSES)
    return pd.DataFrame(columns=COLONNES)


def enregistrer_reponse(reponse: dict) -> None:
    df = charger_reponses()
    df = pd.concat([df, pd.DataFrame([reponse])], ignore_index=True)
    df.to_excel(FICHIER_REPONSES, index=False)


if "envoye" not in st.session_state:
    st.session_state.envoye = False

if "mode_admin" not in st.session_state:
    st.session_state.mode_admin = False

with st.sidebar:
    st.caption("Espace administrateur")
    code = st.text_input("Code admin", type="password")
    if code == "plateau2026":
        st.session_state.mode_admin = True

if st.session_state.mode_admin:
    st.title("Reponses collectees")
    df = charger_reponses()
    st.metric("Nombre de reponses", len(df))
    if len(df) > 0:
        st.dataframe(df, use_container_width=True)
        buffer = io.BytesIO()
        df.to_excel(buffer, index=False)
        st.download_button(
            "Telecharger le fichier Excel",
            data=buffer.getvalue(),
            file_name="etude_marche_costumes_reponses.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        )
    else:
        st.info("Aucune reponse pour le moment.")
    st.stop()

st.title("Votre avis compte")
st.write(
    "Etude sur la location de costumes professionnels au Plateau. "
    "Cela prend 3 minutes, vos reponses restent confidentielles, "
    "et il n'y a pas de bonne ou mauvaise reponse."
)

if st.session_state.envoye:
    st.success("Merci, votre reponse a bien ete enregistree.")
    if st.button("Repondre une nouvelle fois"):
        st.session_state.envoye = False
        st.rerun()
    st.stop()

with st.form("formulaire"):
    st.subheader("Section 1 - Profil")
    statut = st.selectbox(
        "1. Quel est votre statut actuel ?",
        ["", "Stagiaire", "Employe(e) junior", "Etudiant(e) en recherche de stage",
         "Etudiant(e) en soutenance", "Autre"],
    )
    secteur = st.selectbox(
        "2. Dans quel secteur travaillez-vous ou cherchez-vous un poste ?",
        ["", "Banque / Assurance", "Cabinet / Conseil", "Administration", "Autre"],
    )
    plateau = st.radio(
        "3. Travaillez-vous (ou avez-vous un entretien) dans la zone du Plateau ?",
        ["Oui", "Non"], index=None,
    )

    st.subheader("Section 2 - Rapport au costume")
    frequence = st.selectbox(
        "4. Devez-vous porter un costume regulierement pour le travail ?",
        ["", "Tous les jours", "Quelques fois par semaine", "Occasionnellement", "Jamais"],
    )
    possede = st.selectbox(
        "5. Combien de costumes possedez-vous actuellement ?",
        ["", "0", "1", "2", "3 et plus"],
    )
    frein_cout = st.selectbox(
        "6. Le cout d'achat d'un costume est-il un frein pour vous ?",
        ["", "Oui, beaucoup", "Un peu", "Pas vraiment"],
    )
    besoin_ponctuel = st.radio(
        "7. Avez-vous deja eu besoin d'un costume pour une occasion ponctuelle "
        "(entretien, soutenance, mariage) sans en posseder un adapte ?",
        ["Oui", "Non"], index=None,
    )

    st.subheader("Section 3 - Interet pour la location")
    interet = st.selectbox(
        "8. Seriez-vous interesse(e) par un service de location de costumes au Plateau ?",
        ["", "Oui certainement", "Peut-etre", "Non"],
    )
    occasion = st.selectbox(
        "9. Pour quelle occasion seriez-vous le plus susceptible de louer un costume ?",
        ["", "Entretien d'embauche", "Usage quotidien au travail", "Soutenance",
         "Evenement ponctuel", "Autre"],
    )
    duree = st.selectbox(
        "10. Quelle duree de location vous conviendrait le mieux ?",
        ["", "1 jour", "1 semaine", "1 mois en rotation", "Plusieurs mois"],
    )
    prix_jour = st.selectbox(
        "11. Combien seriez-vous pret(e) a payer pour une location d'1 jour ?",
        ["", "Moins de 5 000 FCFA", "5 000 - 8 000 FCFA", "8 000 - 12 000 FCFA", "Plus de 12 000 FCFA"],
    )
    prix_mois = st.selectbox(
        "12. Combien seriez-vous pret(e) a payer pour une formule mensuelle (2 costumes en rotation) ?",
        ["", "Moins de 25 000 FCFA", "25 000 - 35 000 FCFA", "35 000 - 45 000 FCFA", "Plus de 45 000 FCFA"],
    )
    garantie = st.selectbox(
        "13. Un depot de garantie de 20 000 a 30 000 FCFA (rembourse au retour) vous semble-t-il acceptable ?",
        ["", "Oui", "Trop eleve", "A negocier selon le costume"],
    )

    st.subheader("Section 4 - Freins et confiance")
    hesitation = st.selectbox(
        "14. Quelle serait votre principale hesitation a louer un costume plutot que l'acheter ?",
        ["", "Hygiene / proprete", "Disponibilite de ma taille", "Image / qualite percue",
         "Aucune hesitation", "Autre"],
    )
    rassurance = st.text_area(
        "15. Qu'est-ce qui vous rassurerait le plus sur la qualite du service ? (facultatif)"
    )

    st.subheader("Section 5 - Contact (facultatif)")
    whatsapp = st.text_input("16. Numero WhatsApp si vous souhaitez etre informe(e) du lancement")

    envoye = st.form_submit_button("Envoyer mes reponses")

    if envoye:
        champs_obligatoires = [
            statut, secteur, plateau, frequence, possede, frein_cout,
            besoin_ponctuel, interet, occasion, duree, prix_jour,
            prix_mois, garantie, hesitation,
        ]
        if any(c in (None, "") for c in champs_obligatoires):
            st.error("Merci de repondre a toutes les questions obligatoires avant d'envoyer.")
        else:
            enregistrer_reponse({
                "horodatage": datetime.now().isoformat(timespec="seconds"),
                "statut": statut, "secteur": secteur, "plateau": plateau,
                "frequence": frequence, "possede": possede, "frein_cout": frein_cout,
                "besoin_ponctuel": besoin_ponctuel, "interet": interet,
                "occasion": occasion, "duree": duree, "prix_jour": prix_jour,
                "prix_mois": prix_mois, "garantie": garantie, "hesitation": hesitation,
                "rassurance": rassurance, "whatsapp": whatsapp,
            })
            st.session_state.envoye = True
            st.rerun()
