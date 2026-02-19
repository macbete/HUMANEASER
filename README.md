# HUMANEASER

Outil open source de traitement audio pour productions musicales IA (Suno, Udio, etc.).

HUMANEASER applique une chaîne de traitement inspirée des imperfections analogiques
pour enrichir le rendu sonore des exports IA — drift thermique, wow & flutter,
saturation douce, espace ambiant.

Développé par Habib Arbouche (CHAMANE TECH) dans le cadre du projet Voix déshabillée.
Partagé gratuitement avec la communauté des créateurs hybrides IA.

---

## Ce que ça fait

- Jitter et drift thermique asymétrique canal L/R
- Wow & flutter (simulation magnétophone)
- Saturation harmonique douce
- Compression analogique
- Filtre passe-bas double (rolloff naturel)
- Chorus et réverbération légère
- Injection de bruit rose réactive au signal

---

## Installation

### Prérequis
- macOS 13+ (Apple Silicon natif)
- Python 3.10+

### Dépendances
```bash
pip install numpy soundfile pedalboard scipy ttkthemes
```

### Lancer l'application
```bash
python humanize_app.py
```

---

## Utilisation

1. Dépose tes fichiers WAV ou MP3
2. Lance le traitement
3. Le fichier traité est généré dans le même dossier avec le suffixe `_TREATED`

---

## Licence

MIT — libre d'utilisation, modification, redistribution.

---

## Auteur

Habib Arbouche · CHAMANE TECH · Angers, France
Projet Voix déshabillée — musique expérimentale IA
