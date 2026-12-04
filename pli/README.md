# Pli dans le musée 2046

Pli, le marque-page plié, est une mascotte d'interface (défi CESI « Faire revenir une mascotte d'antan »). Ce dossier l'ajoute au musée **sans modifier un seul fichier du musée**.

## Lancer

```sh
python pli/serve.py            # http://127.0.0.1:8766/
```

Ce serveur sert le musée tel quel et ajoute les quatre scripts de Pli juste avant `</body>`, au moment de l'envoi.
- **Le musée seul :** <http://127.0.0.1:8766/?pli=0>, ou `python tools/serve.py` comme d'habitude.

## Tests

```sh
python pli/serve.py                      # dans un terminal
node pli/tests/musee.e2e.js              # dans un autre : 26 vérifications, environ 3 min
```

- **Puppeteer :** le test le prend dans `../NuitInfo-Starter/mascotte-pli/node_modules`, ou dans le dossier indiqué par `PUPPETEER_DIR`.
- **Chrome :** `CHROME_PATH`.

## Fichiers

| Fichier | Rôle |
| --- | --- |
| `pli.js` | le composant Pli (copie de `mascotte-pli/pli.js`, v0.13.0), sans dépendance |
| `musee/contexte.js` | détection : lit ce que le musée écrit déjà (salle, cartel affiché, thème, pause, défilement) et en tire des événements |
| `musee/regles.js` | la logique d'aide : une règle par situation (3 scénarios), plus les questions « Où suis-je ? », « Comment visiter ? » et « Plan du musée » |
| `musee/hote.js` | l'intégration : crée Pli, branche la détection, fournit les actions (par les commandes clavier du musée) et le plan du musée (contenu numérique) |
| `serve.py` | serveur de développement qui ajoute Pli |
| `tests/musee.e2e.js` | tests de bout en bout dans le vrai musée |
| `tests/perf-particules.js` | fluidité de la transformation dans le musée (`HEADFUL=1`), résultats dans `PERF-PARTICULES.md` |
| `PERF-PARTICULES.md` | mesures avant / après de la transformation, ce qui a été changé, critères non tenus |

## Désactiver Pli

- **Une visite :** ajouter `?pli=0` à l'adresse.
- **Pour de bon :** ne pas charger les scripts. Le musée ne dépend de rien dans ce dossier.
- **Pour le visiteur :** il peut faire taire Pli d'un geste (« Chut », Échap), le réduire (« Me faire tout petit ») ou régler sa fréquence. Ces choix sont gardés.

## Mise en ligne (décision d'équipe, non faite)

Pour que Pli soit présent sans `serve.py`, il faudrait ajouter ces quatre lignes à la fin de `index.html`, juste avant `</body>`. Ce serait la seule modification du musée :

```html
<script defer src="pli/pli.js"></script>
<script defer src="pli/musee/contexte.js"></script>
<script defer src="pli/musee/regles.js"></script>
<script defer src="pli/musee/hote.js"></script>
```
