# Coach anglais PM (version libre)

App d'entraînement à l'anglais oral pour la gestion de projet IT.
Aucun serveur, aucun compte, aucune IA. Tes données restent dans ton navigateur.

## Mettre en ligne sur GitHub Pages (5 minutes, depuis le téléphone possible)
1. Crée un dépôt sur github.com (ex. `coach-anglais`). Public est nécessaire pour Pages en compte gratuit.
2. "Add file" puis "Upload files" : dépose tous les fichiers de ce dossier. Valide ("Commit").
3. Settings > Pages > Source : "Deploy from a branch", branche `main`, dossier `/ (root)`. Enregistre.
4. Après 1 à 2 minutes, l'app est à : `https://TON-PSEUDO.github.io/coach-anglais/`
5. Ouvre ce lien sur ton téléphone, puis "Ajouter à l'écran d'accueil". Elle marche ensuite hors ligne.

## Sauvegarde
Tes progrès sont stockés sur l'appareil. Onglet "Mes cartes" > "Exporter" de temps en temps.
Le fichier se restaure sur n'importe quel appareil avec "Restaurer un fichier".

## Contenu
- 3 026 phrases (34 thèmes, niveaux B1 / B2 / C1), anglais australien et néo-zélandais.
- 34 dialogues de gestion de projet, contexte secteur public.
- Ordre d'apprentissage : B1 d'abord, en alternant les thèmes, puis B2, puis C1.

## Ajouter ou corriger du contenu
- Dans l'app : "Mes cartes" (une par une, ou en lot : `français | anglais | note`).
- Dans les fichiers : dossier `sources/`, un fichier texte par thème.
  Format d'une ligne : `niveau|français|anglais|note optionnelle` (niveau 1, 2 ou 3).
  Dialogues : `sources/dialogs*.txt`.
  Puis lance `python3 sources/build_deck.py` et `python3 sources/build_dialogs.py`
  pour régénérer `deck.json` et `dialogs.json`. Ta progression est conservée
  (chaque carte est identifiée par son texte anglais : si tu modifies l'anglais, la carte repart de zéro).
- Après une mise à jour, change `coach-anglais-v2` dans `sw.js` (v3, v4…) pour forcer le rafraîchissement hors ligne.

## Important
L'app doit être ouverte depuis son adresse web (GitHub Pages). Un double-clic sur `index.html` ne charge pas le contenu.
