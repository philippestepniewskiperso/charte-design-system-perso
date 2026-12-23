# charte-perso

<img src="logo/arche.svg" width="96" alt="Logo : une montagne sous une arche">

Mon design system perso, « Glacier » : des gris bleutés, un seul orange, la police [Jost](https://fonts.google.com/specimen/Jost), un filet doublé hérité de l'art déco. Versions jour et nuit.

`tokens.json` est la seule source. `python3 build.py` vérifie les contrastes et régénère tout le reste, sans dépendance.

## Aperçu

| Jour | Nuit |
|---|---|
| <img src="captures/web-jour.png" alt="Page d'exemple, version jour"> | <img src="captures/web-nuit.png" alt="Page d'exemple, version nuit"> |
| <img src="fonds/bureau-jour.png" alt="Fond d'écran ordinateur, jour"> | <img src="fonds/bureau-nuit.png" alt="Fond d'écran ordinateur, nuit"> |

| CV | Courrier |
|---|---|
| <img src="captures/cv.png" alt="Modèle de CV A4"> | <img src="captures/courrier.png" alt="Modèle de courrier A4"> |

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
| `captures/` | Captures d'écran du README |
| `skills/charte-perso/` | Skill pour agents de code |

## Installer

- **Home Assistant** : copier `homeassistant/charte-glacier.yaml` dans `config/themes/`, lancer l'action `frontend.reload_themes`, puis choisir « Charte Glacier » dans le profil.
- **VS Code** : `cd themes/vscode && npx @vscode/vsce package --allow-missing-repository --skip-license`, puis Extensions > … > Installer depuis un VSIX.
- **iTerm2** : ouvrir le fichier `.itermcolors`. **Ghostty** : inclure le fichier `.ghostty` avec `config-file`.
- **Chrome** : `chrome://extensions`, mode développeur, charger `themes/chrome`.
- **Jellyfin** : coller `themes/jellyfin/charte.css` dans le CSS personnalisé du tableau de bord. Client web seulement.
- **Homepage** : copier `themes/homepage/custom.css` dans son dossier de configuration.
- **Gmail** : fond `fonds/bureau-*.png` dans Paramètres > Thème > Mes photos, et signature à coller.
- **WhatsApp** : fond `fonds/whatsapp-*.png` dans Discussions > Fond d'écran.
- **Android** : fond `fonds/telephone-*.png`. Sur Android 12 et plus, le système en tire ses couleurs.
- **Skill** : `ln -s "$PWD/skills/charte-perso" ~/.claude/skills/charte-perso`

Jost doit être installée sur la machine pour les outils hors navigateur. À défaut, Futura ou une police sans empattement prend le relais.
