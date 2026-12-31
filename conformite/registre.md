# Registre de conformité

Tenu par l'agent 10. Une ligne = un fait, l'adresse lue, la date.

## Outils et matières
| Quoi | Usage commercial | Où c'est écrit | Lu le |
| --- | --- | --- | --- |
| MiniMax H3 par vidIQ | **Oui**, usage personnel ou commercial, même sans abonnement en cours, sous réserve des conditions du fournisseur du modèle (non précisées) | Conditions vidIQ, section 14, en vigueur le 19/10/2026 : https://vidiq.com/terms/ | 29/12/2026 |
| FLUX.2 klein 4B sur Cloudflare Workers AI (images) | **Oui**, les résultats sont à nous et leur usage commercial est permis ; aucune carte bancaire pour l'offre gratuite ; un seul compte | https://bfl.ai/legal/terms-of-service (01/08/2026, 1.2(a) et 1.3(e)) et https://www.cloudflare.com/terms/ (2.2.1 et 2.5.1 ; nouvelle version le 15/01/2027, à relire) | 30/12/2026, par une autre session. **Relecture de l'agent 10 le 31/12/2026 : pas faite**, les deux pages lui ont été refusées ; à refaire avant le 15/01/2027 |
| Colab gratuit (l'endroit où tourne notre carnet) | **Non confirmé pour l'endroit.** Les modèles du carnet, eux, permettent le commercial (lignes Wan, FLUX, RIFE, Real-ESRGAN). Les conditions de Colab (modifiées le 13/08/2026) ne contiennent ni « commercial » ni « non-commercial » : ni permis ni interdit | https://research.google.com/colaboratory/tos_v6.html | 31/12/2026 (copie du 30/12/2026) |
| Colab : qui a le droit de s'en servir | Interdit de « share access to your account or use someone else’s account to access Colab » et de « access Colab other than as authorized by Google ». Les activités interdites sont dans la FAQ. **Doute à dire à Rayen** : l'agent 1 y a lu le 29/12/2026 que le contrôle à distance est interdit sur le gratuit ; rien de lu ne dit si Claude qui pilote le carnet dans son Chrome est concerné. Le plus sûr : Rayen lance le carnet lui-même | même adresse ; FAQ https://research.google.com/colaboratory/faq.html refusée à l'agent 10, non relue | 31/12/2026 |
| LTX 2.3 (`ltx23-debut-fin-hf`) | **Non confirmé** : la fiche du modèle permet l'usage « for purposes under the license » ; le texte de cette licence (LICENSE-2) n'a pas pu être lu, accès refusé | https://huggingface.co/Lightricks/LTX-2.3 | 31/12/2026 |
| Wan 2.2 WAMU (`wan22-wamu-hf`) | **Non confirmé** : la page du Space n'indique aucune licence | https://huggingface.co/spaces/r3gm/wan2-2-fp8da-aoti-preview (README) | 31/12/2026 |
| Google Flow (Veo 3.1 Lite) | **Pas d'interdiction trouvée.** Google écrit qu'il ne revendique pas la propriété du contenu créé ; l'aide de Flow renvoie aux conditions générales pour l'usage commercial, et ces conditions n'ont aucune phrase qui l'interdit. Mais aucune phrase ne l'autorise noir sur blanc non plus. Marque invisible SynthID dans chaque clip : ne pas chercher à l'enlever | https://support.google.com/flow/answer/16353333 et https://policies.google.com/terms (en vigueur le 30/07/2026) | 29/12/2026 |
| Wan 2.2 (poids ouverts) | Oui, Apache 2.0 | voir `outils/outils.json` | 29/12/2026 |
| MiniMax H3 et HunyuanVideo en poids ouverts | **STOP** : territoire limité, Europe exclue | voir `outils/outils.json` | 29/12/2026 |
| Voix Kokoro | Oui, Apache 2.0 | skill `pepper-shorts` | 28/12/2026 |
| FLUX.2 klein 4B (images) | Oui, Apache 2.0 pour le modèle ; la page ne parle pas à part des images produites | https://huggingface.co/black-forest-labs/FLUX.2-klein-4B | 30/12/2026 |
| RIFE (fluidité) | Oui, MIT, code et modèles | https://github.com/hzwer/Practical-RIFE | 30/12/2026 |
| Real-ESRGAN (agrandir) | Oui, BSD 3-Clause | https://github.com/xinntao/Real-ESRGAN/blob/master/LICENSE | 30/12/2026 |
| Kaggle (cartes gratuites) | **STOP** : « internal, personal, non-commercial use » ; la chaîne veut gagner de l'argent | https://www.kaggle.com/terms | 30/12/2026 |
| Police Baloo 2 | Oui, SIL Open Font License 1.1 | `polices/OFL-Baloo2.txt` | 29/12/2026 |

## Vidéos d'autres chaînes : STOP
- YouTube refuse la monétisation d'une chaîne qui compile des vidéos courtes d'autres réseaux ou reprend du contenu téléchargé sans le transformer vraiment. La règle vaut **même avec l'accord de l'auteur** et elle touche **toute la chaîne** : https://support.google.com/youtube/answer/1311392 (lu le 29/12/2026).
- En plus, sans l'accord de l'auteur : trois avertissements pour droits d'auteur, et la chaîne peut être fermée, sans pouvoir en créer une autre : https://support.google.com/youtube/answer/2814000 (lu le 29/12/2026).
- Ce qui est permis : regarder, compter, comprendre, puis écrire la nôtre.

## Ce que YouTube demande à une chaîne comme la nôtre
- Une série avec les mêmes personnages est permise si chaque vidéo a sa propre histoire. L'IA est permise si elle sert une vision à nous. Refusé : mêmes situations avec la même fin, modèle répété, diaporama d'images avec peu ou pas de récit (même page).
- Contenu pour enfants : une chaîne surtout faite de vidéos de faible qualité peut sortir du programme partenaire. Exemples de faible qualité : histoire confuse, titre trompeur, comportement négatif encouragé (même page).
- « Made for kids » coupe : commentaires, écrans de fin et fiches, notifications, publicité personnalisée, enregistrement dans une playlist par le spectateur : https://support.google.com/youtube/answer/9632097 (lu le 29/12/2026).
- Marquage du contenu fait par IA : **non confirmé**. Page officielle refusée à l'agent 10 le 31/12/2026, jamais lue : https://support.google.com/youtube/answer/14328491
- Qui doit choisir « made for kids », et selon quels critères : **non confirmé**. Page refusée le 31/12/2026 : https://support.google.com/youtube/answer/9528076

## Contrôle du 31/12/2026 : registre, `outils/outils.json`, `outil_du_jour.py`
- Les trois STOP sur des outils (Kaggle, MiniMax H3 et HunyuanVideo en poids ouverts) donnent bien NON avec `--droit`, et ni le script ni le protocole ne les proposent.
- Google Flow donne NON avec `--droit` (« non confirmé »), mais la liste du jour et le protocole le proposent encore : le choix du jour ne regarde pas le droit. LTX 2.3 et WAMU, « non confirmé » aussi, peuvent sortir dans « À essayer ensuite ».
- Colab donne OUI avec `--droit` : c'est vrai des modèles, pas confirmé pour l'endroit.

## Contes utilisés
Le nom du conte, l'auteur, l'année et le lien sont dans la feuille privée, onglet `Histoires longues` : les écrire ici révélerait une histoire à venir.

| Histoire | Publié avant 1929 | Vérifié le |
| --- | --- | --- |
| L-001 | Oui, 1898, auteur mort en 1904 | 29/12/2026 |
| L-002 | Oui, 1894 | 31/12/2026 |
