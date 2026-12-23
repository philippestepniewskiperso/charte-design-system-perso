#!/usr/bin/env python3
"""Génère toutes les déclinaisons de la charte depuis tokens.json (bibliothèque standard seule).

python3 build.py          régénère les fichiers
python3 build.py --fonds  régénère aussi les fonds d'écran (Chrome requis)
"""
import json, plistlib, shutil, subprocess, sys, tempfile
from pathlib import Path

R = Path(__file__).resolve().parent
T = json.loads((R / "tokens.json").read_text())
J, N = T["jour"], T["nuit"]


def ecrire(chemin, texte):
    p = R / chemin
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(texte if texte.endswith("\n") else texte + "\n")


def js(chemin, objet):
    ecrire(chemin, json.dumps(objet, ensure_ascii=False, indent=2))


def luminance(h):
    f = lambda x: x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4
    r, g, b = (f(int(h[i:i + 2], 16) / 255) for i in (1, 3, 5))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contraste(a, b):
    x, y = sorted((luminance(a), luminance(b)))
    return (y + 0.05) / (x + 0.05)


def verifier():
    for nom, c in (("jour", J), ("nuit", N)):
        for t in ("texte", "texte2", "accent_texte", "ok", "erreur", "attention", "info", "cyan"):
            for f in ("fond", "papier"):
                assert contraste(c[t], c[f]) >= 4.5, f"{nom} : {t} sur {f} = {contraste(c[t], c[f]):.2f}"
        assert contraste(c["sur_accent"], c["accent"]) >= 4.5, nom


# ---------------------------------------------------------------- logo
# Arche, montagne et crevasse ; la pente gauche s'interrompt derrière la tour Perret.
ARCHE = "M20 108V60A40 40 0 0 1 100 60V108M12 108H108"
CREVASSE = "M60 48L67 68L59 84L65 108"
GRAS = f"{ARCHE}M26 98L34.85 84.98M44.69 70.52L60 48L94 98{CREVASSE}"
GRAS_SIMPLE = f"{ARCHE}M26 98L31.62 89.74M47.07 67.01L60 48L94 98{CREVASSE}"
FIN = "M26 108V60A34 34 0 0 1 94 60V108M12 113H108"
# Tour Perret (Grenoble) : socle, fût effilé à nervure, corniche, belvédère, lanterne, flèche.
TOUR = ("M35 108V101H45V108M36.5 101L37.6 61.8M43.5 101L42.4 61.8M40 101V61.8M36.4 61.8H43.6"
        "M37.6 61.8V54.8H42.4V61.8M38.7 54.8V49.9H41.3V54.8M40 49.9V38")
TOUR_SIMPLE = "M34.15 108L36.75 61.8H43.25L45.85 108M40 61.8V38"


def traces(encre, accent, simple=False, gras=None):
    e = gras or (5 if simple else 2)
    fin = "" if simple else f'<path d="{FIN}" stroke="{encre}" stroke-width="{e * .55:g}"/>'
    return (f'<g fill="none" stroke-miterlimit="8">{fin}<path d="{GRAS_SIMPLE if simple else GRAS}" stroke="{encre}" stroke-width="{e}"/>'
            f'<path d="{TOUR_SIMPLE if simple else TOUR}" stroke="{encre}" stroke-width="{e * (.8 if simple else .75):g}"/>'
            f'<path d="M60 14V32" stroke="{accent}" stroke-width="{e}"/></g>')


def svg(contenu, fond=""):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120" role="img" aria-label="Arche">{fond}{contenu}</svg>'


def logos():
    for suffixe, c in (("", J), ("-nuit", N)):
        ecrire(f"logo/arche{suffixe}.svg", svg(traces(c["texte"], c["accent"])))
        ecrire(f"logo/arche-simple{suffixe}.svg", svg(traces(c["texte"], c["accent"], True)))
    ecrire("logo/icone.svg", svg(f'<g transform="translate(12 10) scale(.8)">{traces(N["texte"], N["accent"], True, 6)}</g>',
                                 f'<rect width="120" height="120" rx="26" fill="{J["texte"]}"/>'))


# ---------------------------------------------------------------- web et applications
def css_vars(c, retrait="  "):
    return "\n".join(f"{retrait}--{k.replace('_', '-')}: {v};" for k, v in c.items())


def web():
    base = (R / "web/composants.css").read_text()
    ecrire("web/charte.css", f"""/* Généré par build.py : modifier tokens.json ou web/composants.css. */
@import url("https://fonts.googleapis.com/css2?family=Jost:wght@300;400;500&display=swap");

:root {{
  color-scheme: light;
  --police: {T['police']};
  --police-code: {T['police_code']};
{css_vars(J)}
}}
@media (prefers-color-scheme: dark) {{
  :root:not([data-theme="light"]) {{
    color-scheme: dark;
{css_vars(N, '    ')}
  }}
}}
:root[data-theme="dark"] {{
  color-scheme: dark;
{css_vars(N)}
}}

{base}""")
    cam = lambda k: k.split("_")[0] + "".join(m.title() for m in k.split("_")[1:])
    ts = json.dumps({"jour": {cam(k): v for k, v in J.items()}, "nuit": {cam(k): v for k, v in N.items()},
                     "graphiques": T["graphiques"], "police": T["police"]}, ensure_ascii=False, indent=2)
    ecrire("applications/tokens.ts", f"// Généré par build.py\nexport const charte = {ts} as const;\n")
    ecrire("applications/tailwind.css", "/* Généré par build.py. Tailwind 4 : importer après charte.css. */\n@theme inline {\n"
           + f"  --font-sans: var(--police);\n" + "\n".join(f"  --color-{k.replace('_', '-')}: var(--{k.replace('_', '-')});" for k in J) + "\n}")
    h = lambda v: v[1:]
    ecrire("applications/charte.mplstyle", f"""# Généré par build.py. plt.style.use("chemin/vers/charte.mplstyle")
font.family: sans-serif
font.sans-serif: Jost, Futura, Century Gothic, DejaVu Sans
figure.facecolor: {h(J['papier'])}
axes.facecolor: {h(J['papier'])}
axes.edgecolor: {h(J['filet'])}
axes.labelcolor: {h(J['texte'])}
axes.titlesize: 18
axes.titlelocation: left
axes.spines.top: False
axes.spines.right: False
axes.grid: True
axes.grid.axis: y
axes.axisbelow: True
grid.color: {h(J['surface'])}
text.color: {h(J['texte'])}
xtick.color: {h(J['texte2'])}
ytick.color: {h(J['texte2'])}
lines.linewidth: 2
axes.prop_cycle: cycler('color', [{', '.join("'" + h(c) + "'" for c in T['graphiques'])}])
""")


# ---------------------------------------------------------------- Home Assistant
def homeassistant():
    def mode(c, nuit):
        principal, sur = c["trait"], J["texte"] if nuit else "#ffffff"
        v = {
            "primary-color": principal, "text-primary-color": sur, "accent-color": c["accent"],
            "primary-background-color": c["fond"], "secondary-background-color": c["surface"],
            "card-background-color": c["papier"], "ha-card-background": c["papier"],
            "primary-text-color": c["texte"], "secondary-text-color": c["texte2"], "disabled-text-color": c["roche"],
            "divider-color": c["filet"], "ha-card-border-color": c["surface"],
            "app-header-background-color": c["fond"], "app-header-text-color": c["texte"],
            "sidebar-background-color": c["papier"], "sidebar-text-color": c["texte"], "sidebar-icon-color": c["texte2"],
            "sidebar-selected-text-color": c["texte"], "sidebar-selected-icon-color": c["accent_texte"],
            "state-icon-color": c["texte2"], "state-active-color": c["accent"], "state-inactive-color": c["roche"],
            "success-color": c["ok"], "error-color": c["erreur"], "warning-color": c["attention"], "info-color": c["info"],
            "input-fill-color": c["surface"], "input-ink-color": c["texte"], "input-label-ink-color": c["texte2"],
            "switch-checked-color": c["accent"], "slider-color": c["accent"],
        }
        # Couleurs nommées : HA (red-color), Mushroom (rgb-red) et cartes maison (carte-red).
        noms = {"red": c["erreur"], "orange": c["accent_texte"], "deep-orange": c["accent_texte"], "amber": c["attention"],
                "green": c["ok"], "cyan": c["cyan"], "teal": c["cyan"], "blue": c["info"], "indigo": c["trait"], "grey": c["texte2"]}
        rgb = lambda h: ", ".join(str(int(h[i:i + 2], 16)) for i in (1, 3, 5))
        for n, h in noms.items():
            v |= {f"{n}-color": h, f"rgb-{n}": rgb(h), f"carte-{n}": h}
        # Le mode « chauffe » remplit un grand bouton à icône blanche : pas d'orange en aplat.
        v |= {"rgb-state-climate-heat": rgb(J["texte2"]), "state-climate-heat-color": J["texte2"],
              "carte-allume": c["attention"] + ("33" if nuit else "24"), "carte-allume-fin": c["attention"] + "0a"}
        return "\n".join(f'      {k}: "{x}"' for k, x in v.items())
    communs = {"ha-font-family-body": T["police"], "primary-font-family": T["police"], "paper-font-common-base_-_font-family": T["police"], "mdc-typography-font-family": T["police"], "ha-font-family-heading": T["police"],
               "ha-card-border-radius": "8px", "ha-card-border-width": "1px", "ha-card-box-shadow": "none",
               "carte-poids-chiffre": "300", "carte-poids-titre": "300", "mush-title-font-weight": "300", "mush-card-primary-font-weight": "500"}
    ecrire("homeassistant/charte-glacier.yaml", "# Généré par build.py. À copier dans config/themes/, puis action frontend.reload_themes.\n"
           "Charte Glacier:\n" + "\n".join(f'  {k}: "{v}"' for k, v in communs.items())
           + f"\n  modes:\n    light:\n{mode(J, False)}\n    dark:\n{mode(N, True)}")


# ---------------------------------------------------------------- VS Code
def vscode():
    js("themes/vscode/package.json", {
        "name": "charte-glacier", "displayName": "Charte Glacier", "description": "Thèmes clair et sombre de la charte Glacier.",
        "version": "1.0.0", "publisher": "philippestepniewskiperso", "license": "SEE LICENSE IN LICENSE", "engines": {"vscode": "^1.80.0"}, "categories": ["Themes"],
        "contributes": {"themes": [{"label": "Glacier jour", "uiTheme": "vs", "path": "./themes/glacier-jour.json"},
                                   {"label": "Glacier nuit", "uiTheme": "vs-dark", "path": "./themes/glacier-nuit.json"}]}})
    for nom, c, typ in (("jour", J, "light"), ("nuit", N, "dark")):
        ed = c["papier"]
        ui = {
            "focusBorder": c["roche"], "foreground": c["texte"], "descriptionForeground": c["texte2"], "errorForeground": c["erreur"],
            "editor.background": ed, "editor.foreground": c["texte"], "editorCursor.foreground": c["accent"],
            "editorLineNumber.foreground": c["roche"], "editorLineNumber.activeForeground": c["texte"],
            "editor.lineHighlightBackground": c["surface"] + "55", "editor.selectionBackground": c["roche"] + "55",
            "editor.findMatchBackground": c["accent"] + "77", "editor.findMatchHighlightBackground": c["accent"] + "33",
            "editorIndentGuide.background1": c["surface"], "editorIndentGuide.activeBackground1": c["roche"],
            "editorWidget.background": c["fond"], "editorWidget.border": c["filet"], "editorError.foreground": c["erreur"],
            "editorWarning.foreground": c["attention"], "editorInfo.foreground": c["info"],
            "activityBar.background": c["fond"], "activityBar.foreground": c["texte"], "activityBar.inactiveForeground": c["texte2"],
            "activityBar.activeBorder": c["accent"], "activityBarBadge.background": c["accent"], "activityBarBadge.foreground": c["sur_accent"],
            "sideBar.background": c["fond"], "sideBar.foreground": c["texte"], "sideBar.border": c["surface"],
            "sideBarSectionHeader.background": c["fond"], "list.activeSelectionBackground": c["surface"], "list.activeSelectionForeground": c["texte"],
            "list.inactiveSelectionBackground": c["surface"], "list.hoverBackground": c["surface"] + "88", "list.highlightForeground": c["accent_texte"],
            "tab.activeBackground": ed, "tab.activeForeground": c["texte"], "tab.inactiveBackground": c["fond"], "tab.inactiveForeground": c["texte2"],
            "tab.activeBorderTop": c["accent"], "tab.border": c["surface"], "editorGroupHeader.tabsBackground": c["fond"],
            "titleBar.activeBackground": c["fond"], "titleBar.activeForeground": c["texte"], "titleBar.inactiveBackground": c["fond"],
            "statusBar.background": J["texte"], "statusBar.foreground": N["texte"], "statusBar.debuggingBackground": c["accent"], "statusBar.debuggingForeground": c["sur_accent"],
            "statusBar.noFolderBackground": J["texte"], "statusBarItem.remoteBackground": N["surface"], "statusBarItem.remoteForeground": N["texte"],
            "button.background": c["accent"], "button.foreground": c["sur_accent"], "button.secondaryBackground": c["surface"], "button.secondaryForeground": c["texte"],
            "input.background": ed, "input.border": c["filet"], "input.foreground": c["texte"], "input.placeholderForeground": c["texte2"],
            "dropdown.background": ed, "dropdown.border": c["filet"], "badge.background": c["surface"], "badge.foreground": c["texte"],
            "panel.background": ed, "panel.border": c["filet"], "panelTitle.activeBorder": c["accent"], "textLink.foreground": c["accent_texte"],
            "menu.background": ed, "quickInput.background": c["fond"], "notifications.background": c["fond"], "progressBar.background": c["accent"],
            "gitDecoration.addedResourceForeground": c["ok"], "gitDecoration.untrackedResourceForeground": c["ok"],
            "gitDecoration.modifiedResourceForeground": c["attention"], "gitDecoration.deletedResourceForeground": c["erreur"],
            "terminal.background": ed, "terminal.foreground": c["texte"], **{f"terminal.ansi{k}": v for k, v in ansi(c, typ).items()},
        }
        r = lambda sc, coul, st=None: {"scope": sc, "settings": {"foreground": coul, **({"fontStyle": st} if st else {})}}
        js(f"themes/vscode/themes/glacier-{nom}.json", {"$schema": "vscode://schemas/color-theme", "name": f"Glacier {nom}", "type": typ, "semanticHighlighting": True,
            "colors": ui, "tokenColors": [
                r(["comment", "punctuation.definition.comment"], c["texte2"], "italic"),
                r(["keyword", "storage", "keyword.operator.new"], c["accent_texte"]),
                r(["string", "markup.inline.raw"], c["ok"]), r(["constant.numeric", "constant.language", "support.constant"], c["attention"]),
                r(["entity.name.function", "support.function"], c["info"]), r(["entity.name.type", "entity.name.class", "support.type", "support.class"], c["trait"], "bold"),
                r(["entity.name.tag"], c["accent_texte"]), r(["entity.other.attribute-name", "support.type.property-name"], c["info"]),
                r(["variable", "meta.definition.variable"], c["texte"]), r(["variable.parameter"], c["texte"], "italic"),
                r(["punctuation", "keyword.operator"], c["texte2"]), r(["invalid"], c["erreur"]),
                r(["markup.heading"], c["texte"], "bold"), r(["markup.bold"], c["texte"], "bold"), r(["markup.italic"], c["texte"], "italic"),
                r(["markup.inserted"], c["ok"]), r(["markup.deleted"], c["erreur"])]})


# ---------------------------------------------------------------- terminal
NOMS = ["Black", "Red", "Green", "Yellow", "Blue", "Magenta", "Cyan", "White"]


def ansi(c, typ):
    clair = typ == "light"
    bas = [J["texte"] if clair else N["surface"], c["erreur"], c["ok"], c["attention"], c["info"], c["accent_texte"], c["texte2"], J["filet"]]
    haut = [J["texte2"] if clair else N["roche"], *bas[1:6], c["trait"], J["roche"] if clair else N["texte"]]
    return {**dict(zip(NOMS, bas)), **{f"Bright{k}": v for k, v in zip(NOMS, haut)}}


def terminal():
    for nom, c, typ in (("jour", J, "light"), ("nuit", N, "dark")):
        a = list(ansi(c, typ).values())
        ecrire(f"themes/terminal/glacier-{nom}.ghostty", "\n".join(f"palette = {i}={v}" for i, v in enumerate(a))
               + f"\nbackground = {c['papier']}\nforeground = {c['texte']}\ncursor-color = {c['accent']}\nselection-background = {c['surface']}\nselection-foreground = {c['texte']}")
        comp = lambda h: {"Color Space": "sRGB", "Alpha Component": 1.0, **{f"{n} Component": int(h[i:i + 2], 16) / 255 for n, i in (("Red", 1), ("Green", 3), ("Blue", 5))}}
        d = {f"Ansi {i} Color": comp(v) for i, v in enumerate(a)}
        d.update({"Background Color": comp(c["papier"]), "Foreground Color": comp(c["texte"]), "Bold Color": comp(c["texte"]), "Cursor Color": comp(c["accent"]),
                  "Cursor Text Color": comp(c["sur_accent"]), "Selection Color": comp(c["surface"]), "Selected Text Color": comp(c["texte"]), "Link Color": comp(c["accent_texte"])})
        (R / f"themes/terminal/glacier-{nom}.itermcolors").write_bytes(plistlib.dumps(d))


# ---------------------------------------------------------------- navigateur, Jellyfin, Homepage, Gmail
def divers():
    rgb = lambda h: [int(h[i:i + 2], 16) for i in (1, 3, 5)]
    js("themes/chrome/manifest.json", {"manifest_version": 3, "name": "Charte Glacier", "version": "1.0", "theme": {"colors": {
        "frame": rgb(J["surface"]), "frame_inactive": rgb(J["fond"]), "toolbar": rgb(J["fond"]), "tab_text": rgb(J["texte"]), "tab_background_text": rgb(J["texte2"]),
        "bookmark_text": rgb(J["texte"]), "toolbar_button_icon": rgb(J["trait"]), "omnibox_background": rgb(J["papier"]), "omnibox_text": rgb(J["texte"]),
        "ntp_background": rgb(J["fond"]), "ntp_text": rgb(J["texte"]), "ntp_link": rgb(J["accent_texte"])}}})
    ecrire("themes/jellyfin/charte.css", f"""/* Généré par build.py. Tableau de bord > Général > CSS personnalisé. Client web seulement. */
@import url("https://fonts.googleapis.com/css2?family=Jost:wght@300;400;500&display=swap");
html, body, .emby-input, .emby-textarea, .emby-select, .emby-button {{ font-family: {T['police']}; }}
h1, h2, h3, .sectionTitle {{ font-weight: 300; }}
html, body, .backgroundContainer, .dialog, .mainDrawer {{ background-color: {N['fond']}; color: {N['texte']}; }}
.skinHeader-withBackground, .skinHeader.semiTransparent {{ background: {N['papier']}; }}
.cardBox:not(.visualCardBox) .cardPadder, .visualCardBox, .paperList, .formDialogHeader, .formDialogFooter {{ background-color: {N['papier']}; }}
.emby-input, .emby-textarea, .emby-select-withcolor {{ background: {N['surface']}; border: 1px solid {N['filet']}; color: {N['texte']}; }}
.emby-input:focus, .emby-textarea:focus, .emby-select-withcolor:focus {{ border-color: {N['roche']} !important; }}
.raised {{ background: {N['surface']}; color: {N['texte']}; }}
.button-submit, .detailButton.btnPlay {{ background: {N['accent']}; color: {N['sur_accent']}; }}
.button-link, .navMenuOption-selected, .emby-tab-button-active {{ color: {N['accent_texte']} !important; }}
.navMenuOption-selected {{ background: {N['surface']} !important; }}
.itemProgressBarForeground, .mdl-slider-background-lower, .countIndicator, .playedIndicator {{ background-color: {N['accent']}; color: {N['sur_accent']}; }}
.secondaryText, .cardText-secondary, .fieldDescription {{ color: {N['texte2']}; }}
""")
    ecrire("themes/homepage/custom.css", f"""/* Généré par build.py. À copier dans config/custom.css (gethomepage.dev), avec theme: dark. */
@import url("https://fonts.googleapis.com/css2?family=Jost:wght@300;400;500&display=swap");
html, body, #page_wrapper {{ font-family: {T['police']}; background-color: {N['fond']} !important; color: {N['texte']}; }}
.service-card, .bookmark > a {{ background-color: {N['papier']} !important; border: 1px solid {N['surface']}; border-radius: 8px; box-shadow: none !important; }}
.service-card:hover, .bookmark > a:hover {{ border-color: {N['roche']}; }}
.service-group-name, .bookmark-group-name {{ font-weight: 300; font-size: 1.4rem; color: {N['texte']}; }}
.service-description, .bookmark-description {{ color: {N['texte2']}; }}
.service-block {{ background-color: {N['surface']} !important; }}
""")
    ecrire("themes/gmail/signature.html", f"""<!-- Ouvrir dans un navigateur, sélectionner, copier, coller dans Gmail > Paramètres > Signature. -->
<table cellpadding="0" cellspacing="0" style="font-family: Jost, Futura, 'Century Gothic', Arial, sans-serif; color: {J['texte']}">
<tr><td style="border-top: 1px solid {J['texte']}; border-bottom: 1px solid {J['texte']}; height: 3px; line-height: 3px; font-size: 1px">&nbsp;</td></tr>
<tr><td style="padding-top: 10px; font-size: 18px">Prénom Nom</td></tr>
<tr><td style="font-size: 14px; color: {J['texte2']}">Ce que je fais, ville</td></tr>
<tr><td style="font-size: 14px"><a href="https://exemple.fr" style="color: {J['accent_texte']}">exemple.fr</a></td></tr>
</table>
""")


# ---------------------------------------------------------------- palette du README
def palette():
    cles, l, h = ("fond", "surface", "filet", "roche", "trait", "texte", "accent"), 112, 72
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{l * len(cles)}" height="232" font-family="Jost, Futura, \'Century Gothic\', sans-serif">']
    for r, c in enumerate((J, N)):
        y = r * 116
        out.append(f'<rect y="{y}" width="{l * len(cles)}" height="116" fill="{c["fond"]}"/>')
        for i, k in enumerate(cles):
            x = i * l
            cadre = f'x="{x + .5}" y="{y + .5}" width="{l - 1}" height="{h - 1}" stroke="{c["filet"]}"' if k == "fond" else f'x="{x}" y="{y}" width="{l}" height="{h}"'
            out += [f'<rect {cadre} fill="{c[k]}"/>',
                    f'<text x="{x + 12}" y="{y + h + 20}" font-size="13" fill="{c["texte"]}">{k}</text>',
                    f'<text x="{x + 12}" y="{y + h + 37}" font-size="12" font-family="Menlo, monospace" fill="{c["texte2"]}">{c[k]}</text>']
    ecrire("captures/palette.svg", "\n".join(out + ["</svg>"]))


# ---------------------------------------------------------------- fonds d'écran
def fonds():
    chrome = next((c for c in ("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", shutil.which("google-chrome"), shutil.which("chromium")) if c and Path(c).exists()), None)
    if not chrome:
        sys.exit("Chrome introuvable : fonds non générés.")
    with tempfile.TemporaryDirectory() as tmp:
        for nom, c in (("jour", J), ("nuit", N)):
            logo = lambda x, y, s, g: f'<g transform="translate({x} {y}) scale({s})">{traces(c["trait"], c["accent"], False, g)}</g>'
            motif = "".join(f'<g transform="translate({x + (y // 210 % 2) * 120} {y}) scale(.62)">{traces(c["surface"], c["filet"], True, 2.4)}</g>'
                            for y in range(-60, 3200, 210) for x in range(-140, 1500, 240))
            for usage, w, h, dessin in (("telephone", 1440, 3120, logo(570, 1980, 2.5, 1.6)), ("bureau", 2560, 1440, logo(2170, 1090, 2, 1.5)), ("whatsapp", 1440, 3120, motif)):
                page = Path(tmp) / "f.html"
                page.write_text(f'<body style="margin:0"><svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" style="display:block"><rect width="100%" height="100%" fill="{c["fond"]}"/>{dessin}</svg>')
                subprocess.run([chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--user-data-dir={tmp}/p", f"--window-size={w},{h}",
                                f"--screenshot={R}/fonds/{usage}-{nom}.png", page.as_uri()], check=True, capture_output=True)


if __name__ == "__main__":
    verifier()
    for etape in (logos, web, homeassistant, vscode, terminal, divers, palette):
        etape()
    if "--fonds" in sys.argv:
        fonds()
    print("Charte générée.")
