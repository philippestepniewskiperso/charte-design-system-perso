<p align="center">
  <img src="logo/arche.svg" width="112" alt="Logo : une montagne et la tour Perret sous une arche">
</p>

<h1 align="center">Glacier</h1>

<p align="center">
  Mon design system perso, en version jour et nuit :<br>
  web, applis, documents, Home Assistant, éditeur, terminal, navigateur, téléphone.
</p>

<p align="center">
  <img src="captures/web-jour.png" width="49%" alt="Page d'exemple, version jour">
  <img src="captures/web-nuit.png" width="49%" alt="Page d'exemple, version nuit">
</p>

## Les règles

- **Précis d'abord.** Tout est aligné, rien ne se chevauche. Un ou deux chiffres dominent l'écran, et le reste tient autour en petit.
- **Des gris bleutés** pour presque tout.
- **Un seul orange**, `#ff6b3d`, et il reste rare : il marque l'action principale ou l'instant présent, comme l'heure actuelle ou le poste actuel. Jamais en décor.
- **La police [Jost](https://fonts.google.com/specimen/Jost)** : 300 pour les grands titres et les grands chiffres, 400 pour le texte, 500 pour les boutons.
- **Un filet doublé**, hérité de l'art déco, sépare les grandes parties.
- **Le logo Arche** reste petit et filaire.
- **Jour et nuit** pour chaque écran. Le papier reste clair.

<img src="captures/palette.svg" alt="Palette jour et nuit : fond, surface, filet, roche, trait, texte, accent">

## Une seule source

Toutes les valeurs sont dans `tokens.json`. `python3 build.py` vérifie les contrastes (WCAG AA, 4,5:1 au minimum) puis régénère le reste, sans dépendance : CSS, tokens TypeScript et Tailwind, thèmes VS Code, terminal, Home Assistant et Chrome, logos, palette ci-dessus. `python3 build.py --fonds` refait aussi les fonds d'écran, avec Chrome.

Une couleur se change donc à un seul endroit, et tout le reste suit.

## Aperçu

| CV | Courrier |
|---|---|
| <img src="captures/cv.png" alt="Modèle de CV A4"> | <img src="captures/courrier.png" alt="Modèle de courrier A4"> |

| Fond d'écran, jour | Fond d'écran, nuit |
|---|---|
| <img src="fonds/bureau-jour.png" alt="Fond d'écran ordinateur, jour"> | <img src="fonds/bureau-nuit.png" alt="Fond d'écran ordinateur, nuit"> |

## Contenu

| Dossier | Contenu |
|---|---|
| `web/` | CSS prête à l'emploi et page d'exemple |
| `applications/` | Tokens TypeScript, Tailwind 4, style matplotlib |
| `documents/` | Modèles CV et courrier A4, export PDF |
| `homeassistant/` | Thème Home Assistant |
| `themes/` | VS Code, terminal (iTerm2, Ghostty), Chrome, Jellyfin, Homepage, signature Gmail |
| `fonds/` | Fonds d'écran téléphone, ordinateur, WhatsApp |
| `logo/` | Logo détaillé, simplifié, de nuit, et icône |
| `captures/` | Images du README (la palette est générée, les captures sont faites à la main) |
| `skills/charte-perso/` | Skill pour agents de code |

## Installer

- **Home Assistant** : copier `homeassistant/charte-glacier.yaml` dans `config/themes/`, lancer l'action `frontend.reload_themes`, puis choisir « Charte Glacier » dans le profil. Le thème fournit aussi les couleurs nommées (`red-color`, `rgb-red` pour Mushroom) et des variables `carte-*` pour les cartes personnalisées.
- **VS Code** : `cd themes/vscode && npx @vscode/vsce package --allow-missing-repository`, puis Extensions > … > Installer depuis un VSIX.
- **iTerm2** : ouvrir le fichier `.itermcolors`. **Ghostty** : inclure le fichier `.ghostty` avec `config-file`.
- **Chrome** : `chrome://extensions`, mode développeur, charger `themes/chrome`.
- **Jellyfin** : coller `themes/jellyfin/charte.css` dans le CSS personnalisé du tableau de bord. Client web seulement.
- **Homepage** : copier `themes/homepage/custom.css` dans son dossier de configuration et mettre `theme: dark` dans `settings.yaml`.
- **Gmail** : fond `fonds/bureau-*.png` dans Paramètres > Thème > Mes photos, et signature à coller.
- **WhatsApp** : fond `fonds/whatsapp-*.png` dans Discussions > Fond d'écran.
- **Android** : fond `fonds/telephone-*.png`. Sur Android 12 et plus, le système en tire ses couleurs.
- **Skill** : `ln -s "$PWD/skills/charte-perso" ~/.claude/skills/charte-perso`

Jost doit être installée sur la machine pour les outils hors navigateur. À défaut, Futura ou une police sans empattement prend le relais.

## Licence

Tous droits réservés. Ce dépôt est public pour consultation seulement : ni copie, ni réutilisation, ni œuvre dérivée, ni entraînement d'IA sans accord écrit. Détails dans [LICENSE](LICENSE).
