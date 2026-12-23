---
name: charte-perso
description: Applique la charte graphique perso de Philippe (« Glacier » : gris bleutés, un orange, police Jost, filet doublé, logo Arche filaire) à une page web, une appli, un dashboard Home Assistant, un CV, un courrier, un graphique ou un thème d'outil. À utiliser dès qu'un projet perso a une interface ou un document à mettre en forme, ou quand l'utilisateur dit « ma charte », « mon design system », « à mon style », « mon logo », même s'il ne nomme pas la charte. Ne pas utiliser pour un livrable OCTO ou Accenture, qui a ses propres skills.
---

# Charte perso

La source est le repo `~/projets/charte-perso` (le dossier deux niveaux au-dessus de ce fichier, une fois le lien symbolique résolu). `tokens.json` fait foi pour les couleurs : le lire, ne pas recopier les valeurs de mémoire.

## Quoi prendre

| Besoin | Fichier |
|---|---|
| Page web, appli web | `web/charte.css` (jour et nuit, composants), exemple dans `web/exemple.html` |
| Tailwind 4, TypeScript | `applications/tailwind.css`, `applications/tokens.ts` |
| Graphiques Python | `applications/charte.mplstyle` |
| CV, courrier | copier `documents/cv.html` ou `courrier.html`, puis `documents/pdf.sh` |
| Home Assistant | `homeassistant/charte-glacier.yaml` |
| Thèmes d'outils, fonds d'écran | `themes/`, `fonds/` |
| Logo | `logo/` |

Dans un projet, copier les fichiers utiles : pas de dépendance vers ce repo à l'exécution. Ne jamais mettre de coordonnées réelles dans ce repo, il est public.

## Règles

1. **Précis d'abord.** Tout est aligné, rien ne se chevauche, un ou deux chiffres dominent l'écran et le reste tient autour en petit.
2. **L'orange est rare.** Il marque l'action principale ou l'instant présent (heure actuelle, poste actuel). Jamais en décor ni en grand aplat. Texte sombre dessus, jamais blanc. Pour un texte orange, utiliser `accent_texte`.
3. **Jost.** Grands titres et grands chiffres en 300, texte en 400, boutons et petits titres en 500. Pas de titres en capitales.
4. **Le filet doublé** sépare les grandes parties. Un par écran ou presque.
5. **Le logo reste petit et filaire.** Une arche abrite une montagne et la tour Perret, à gauche. `arche` à partir de 90 px environ, `arche-simple` en dessous, `-nuit` sur fond sombre, `icone` pour favicon et appli. Ne pas l'enrichir, le remplir ni l'agrandir en illustration.
6. **Jour et nuit** sont tous les deux obligatoires pour un écran. Un document papier est toujours clair.
7. Une graduation d'altimètre peut servir d'échelle (cadran, frise), si elle mesure vraiment quelque chose.

## À éviter

Dégradés, ombres portées, dorures et éventails façon Gatsby, paysages illustrés, emojis en guise d'icônes, cartes arrondies partout.

## Modifier la charte

Changer `tokens.json` ou `web/composants.css`, puis lancer `python3 build.py` : il vérifie les contrastes et régénère tout. Ne pas éditer un fichier marqué « Généré par build.py ».
