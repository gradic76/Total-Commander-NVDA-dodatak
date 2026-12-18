# Blind Commander by Nemoviz

Scripts JAWS et extension NVDA pour Total Commander.

## De quoi s'agit-il

Des scripts pour JAWS et une extension pour NVDA qui rendent Total Commander entièrement utilisable avec un lecteur d'écran. Ils fonctionnent avec Total Commander dans n'importe quelle langue d'interface et avec ses réglages d'usine. Ils ne modifient pas les réglages de Total Commander.

Les scripts et l'extension fonctionnent de la même façon et utilisent les mêmes touches. Là où les touches diffèrent, le manuel les donne séparément pour chaque lecteur d'écran.

## Ce que cela apporte

- Panneaux de fichiers : les flèches lisent seulement le nom de l'élément, les autres données sont sur Alt+1 à Alt+9. La sélection s'entend toujours.
- Onglets de dossiers, liste des onglets et historique des dossiers : vous savez toujours sur quel onglet vous êtes, et où.
- Dialogues de Total Commander : questions et confirmations s'entendent dès l'ouverture, et un dialogue entier se lit avec un seul raccourci.
- Copie, déplacement et suppression : progression à la demande et toutes les 25 secondes, sans pourcentages incessants.
- Lister (F3) : mode d'affichage, recherche et position dans le fichier.
- Comparaison par contenu, synchronisation de répertoires et renommage multiple : lisibles, avec en plus un aperçu du résultat complet dans une fenêtre virtuelle (Alt+Maj+V).
- Les contrôles sans nom ont désormais leurs vrais noms, à quelques exceptions près.

## Ce qu'il vous faut

- Total Commander 11, 64 bits. Les scripts et l'extension ont été faits dessus ; les versions antérieures sont à vos risques.
- Avec JAWS : JAWS 2025 ou plus récent.
- Avec NVDA : NVDA 2026.1 ou plus récent, les versions antérieures à vos risques. L'extension fonctionne aussi avec Total Commander 32 bits.

## Installation

Le programme d'installation propose trois cases à cocher : JAWS, NVDA et les réglages recommandés de Total Commander, et installe l'un, deux ou tous. Pour JAWS, il trouve les versions installées de JAWS 2025 et plus récentes et y place les scripts. Pour NVDA, il remet l'extension à NVDA, qui l'installe de la manière habituelle. Les réglages recommandés sont facultatifs : la liste des modifications est montrée d'abord, et le fichier de réglages existant est conservé en copie.

Avec NVDA : l'extension ne peut pas fonctionner avec d'autres extensions pour Total Commander. Désactivez-les ou supprimez-les avant l'installation.

## Langue

Ce que le lecteur d'écran dit et qui vient de Total Commander suit la langue de Total Commander. Les messages propres aux scripts et à l'extension existent en 21 langues : les 19 fournies avec Total Commander, plus le croate et le serbe.

- Avec JAWS : vous choisissez la langue des messages dans Quick Settings (Insert+V).
- Avec NVDA : les messages suivent la langue de NVDA.

## Aide

- Avec JAWS : Insert+F1 donne l'aide de l'endroit où vous êtes, Insert+H la liste des touches des scripts, et Insert+F1 pressé deux fois rapidement ouvre le manuel complet.
- Avec NVDA : l'aide de l'extension est dans le gestionnaire d'extensions, et les touches se modifient dans NVDA sous Préférences, Gestes de commandes, catégorie Total Commander.

Le manuel complet : [manual-fr.md](manual-fr.md).

## Écrivez-nous

Les dialogues des plugins de Total Commander sont le plus souvent des dialogues Windows ordinaires, que le lecteur d'écran lit tout seul. Si vous tombez sur une partie de Total Commander ou d'un plugin qui n'est pas lue, [écrivez-nous](mailto:support@nemoviz.org).

## Auteurs et licence

Conception et projet : Nemoguća vizija. Programmation : Claude (Anthropic).

Scripts JAWS : licence MIT. Extension NVDA : licence GPL-2.0.
