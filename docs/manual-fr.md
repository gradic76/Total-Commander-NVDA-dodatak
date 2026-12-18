# Blind Commander by Nemoviz

Extension pour JAWS et NVDA.

## Avant de commencer

Ce manuel décrit seulement ce que les scripts et l'extension modifient ou ajoutent. Tout le reste de Total Commander fonctionne comme le décrit son aide, et votre lecteur d'écran le lit tout seul.

Les noms et textes qui viennent de Total Commander (noms des panneaux, titres des colonnes, noms des affichages) sont prononcés dans la langue de Total Commander. Les exemples de ce manuel viennent du Total Commander français.

## Aide dans le programme

- Si vous utilisez JAWS : Insert+F1 donne l'aide de l'endroit où vous êtes (panneau, Lister, comparaison, synchronisation, liste des onglets). Insert+H donne la liste des touches des scripts, et Insert+F1 pressé deux fois rapidement ouvre le manuel complet. Insert+Q donne la version des scripts.
- Si vous utilisez NVDA : l'aide de l'extension s'ouvre depuis le gestionnaire d'extensions. Toutes les touches de l'extension se modifient dans Préférences, Gestes de commandes, catégorie Total Commander.

## Introduction et notions de base

Total Commander, qui s'appelait Windows Commander jusqu'en 2002, est né comme version Windows de Norton Commander pour DOS. Norton Commander était une interface DOS qui facilitait le travail en ligne de commande, et à l'époque de DOS, et même des premiers Windows 3.x, il n'y avait guère d'ordinateur sans lui. Avec Windows 95 et les versions suivantes, il a perdu son intérêt, car il avait certaines limites. Symantec a sorti Norton Commander 95, mais il était très lent et lourd et ne s'est pas imposé. Entre-temps, Christian Ghisler, programmeur suisse, a commencé en 1993 à développer Windows Commander, qu'il a plus tard renommé Total Commander à cause du mot "Windows" dans le nom. Il s'est révélé meilleur et plus performant à l'usage, les utilisateurs l'ont adopté, et il est développé encore aujourd'hui. Pour en savoir plus : www.ghisler.com.

Le principe de base est d'avoir deux panneaux ouverts en même temps, gauche et droit. Chacun montre un dossier de votre disque, par exemple C:\Windows et D:\Documents. Avec des raccourcis clavier, vous effectuez toute une série d'opérations sur les fichiers et dossiers entre les deux panneaux. En plus des opérations courantes, vous pouvez compresser, c'est-à-dire archiver, et décompresser les formats les plus courants comme .zip, .rar et .7z, sans avoir à installer ces programmes, car Commander les prend en charge lui-même.

Il offre aussi un outil très puissant de renommage multiple, la synchronisation de dossiers, la comparaison de fichiers par contenu, un client FTP, l'accès réseau et plus encore. Enfin, vous pouvez créer dans Total Commander votre propre menu Démarrer, entièrement à votre goût, et vous passer complètement du menu Démarrer de Windows.

Sur le site officiel, vous trouverez aussi de nombreux plugins qui étendent ses fonctions, mais nous vous laissons ce choix.

### Les actions les plus courantes et leurs raccourcis

- Tab : passer d'un panneau à l'autre
- Alt+F1 et Alt+F2 : changer de lecteur dans le panneau gauche ou droit
- F5 : copier
- F6 : déplacer
- F7 : nouveau dossier
- F8 ou Suppr : supprimer
- Maj+F5 : copier un fichier ou un dossier au même endroit, sous un nouveau nom
- Maj+F6 : renommer
- Alt+F5 : créer une archive
- Alt+F6 : décompresser une archive
- F2 : actualiser le panneau
- F3 : visualiser (Lister)
- F4 : éditer (fichiers texte, dans le Bloc-notes par défaut)

Total Commander couvre presque toutes ses fonctions par des raccourcis clavier, et vous les trouverez toutes dans son aide officielle. La liste ci-dessus est le strict nécessaire pour vous repérer si vous débutez avec Total Commander.

L'essentiel du travail de ces scripts JAWS et de cette extension NVDA consiste à faire en sorte que tout ce qui concerne les panneaux, tous les dialogues et fenêtres supplémentaires soient lus correctement et que toutes leurs informations soient accessibles, pour que vous sachiez ce que vous faites. Comme Commander a vraiment d'excellents raccourcis, les scripts en ajoutent peu : seulement ce qu'il fallait au-delà de Commander et des commandes habituelles du lecteur d'écran.

Plus de détails ci-dessous.

## Panneaux de fichiers

### Se déplacer

- Flèche haut et Flèche bas parcourent les fichiers et dossiers.
- L'élément ".." remonte au dossier parent, et vous entendez aussi où il mène, par exemple ".. Documents".
- F2 et Ctrl+R actualisent le panneau, avec un son bref.

### Passer d'un panneau à l'autre

Total Commander est divisé en un panneau gauche et un panneau droit, entre lesquels Tab vous fait passer. Au passage, le panneau est annoncé (gauche ou droite), et si le panneau a plusieurs onglets ouverts, aussi le numéro de l'onglet actif, puis l'élément où vous êtes.

### Sélection

Dans Total Commander, on sélectionne traditionnellement avec la touche Insert. Comme Insert est par défaut la touche du lecteur d'écran, c'était un peu gênant. Heureusement, Total Commander permet aussi de sélectionner avec la barre d'espace, ce qui a réglé le problème.

Quand vous appuyez sur la barre d'espace sur un élément, vous entendez "sélectionné", et un nouvel appui sur le même élément donne "non sélectionné". Pour sélectionner plusieurs éléments, il suffit de parcourir la liste avec les flèches et de sélectionner au passage ce dont vous avez besoin avec la barre d'espace. Contrairement à l'Explorateur Windows, vous n'avez pas besoin de maintenir Ctrl.

Remarque : la barre d'espace sur un dossier calcule sa taille et l'affiche à la place de &lt;DIR&gt; dans la colonne de taille de l'affichage Complet. Pour les gros dossiers, cela peut prendre du temps ; vous pouvez le désactiver dans le menu Options, Configuration, page Opération.

La touche Insert n'a pas complètement perdu sa fonction : pressée deux fois rapidement, elle sélectionne toujours, mais elle se comporte un peu différemment de la barre d'espace. Après la sélection, Insert passe automatiquement à l'élément suivant, et vous entendez par exemple "Document 1.docx sélectionné, Document 2.docx". Sélectionner un dossier avec Insert ne calcule pas sa taille.

Les différences entre les deux touches sont minimes, et quel que soit votre choix, vous ne vous tromperez pas. Insert est pratique pour sélectionner plusieurs fichiers à la suite, car elle descend toute seule. La barre d'espace a l'avantage qu'on ne l'appuie qu'une fois et qu'elle donne plus facilement la taille d'un dossier. C'est une question d'habitude.

### Colonnes et détails

- Alt+1 à Alt+9 : les colonnes après le nom, avec le titre de l'en-tête, par exemple "Taille : 99". Les colonnes suivent leur ordre dans Total Commander, donc elles fonctionnent dans tous les affichages et avec vos colonnes personnalisées. Dans l'affichage Complet : Alt+1 taille, Alt+2 date et heure, Alt+3 attributs. Une colonne qui n'existe pas : "Non disponible". Pressé deux fois rapidement : toutes les données des colonnes de l'élément dans une fenêtre de consultation.
- La ligne entière de l'élément avec sa position : la touche du lecteur d'écran et Flèche haut (Insert+Flèche haut). Si vous utilisez NVDA avec la disposition clavier ordinateur portable : NVDA+L.
- La ligne d'état du panneau actif (nombre et taille des éléments sélectionnés) : avec JAWS, Insert+Page suivante ; avec NVDA, NVDA+Fin (en disposition portable NVDA+Maj+Fin). Avec NVDA : Fin est la touche du bloc des flèches, pas Fin du pavé numérique, car la touche NVDA avec le Fin numérique est une commande propre à NVDA.
- La ligne d'état et l'espace libre de l'autre panneau, par exemple pour vérifier la destination avant de copier : avec JAWS, Maj+Insert+Page suivante ; avec NVDA, NVDA+Maj+Fin. Avec NVDA en disposition portable, cette commande n'a pas de touche par défaut, car NVDA+Maj+Fin y est la ligne d'état ; attribuez-lui la vôtre dans Préférences, Gestes de commandes, catégorie Total Commander.
- Alt+Maj+P : le panneau actif et son chemin, par exemple "Panneau gauche, c:\Documents". Pressé deux fois rapidement, le chemin est copié dans le presse-papiers.

### Affichages et tri

Dans Total Commander, vous pouvez afficher et ranger fichiers et dossiers de bien des manières. Toutes les possibilités et leurs raccourcis sont dans le menu Affichage. Les scripts et l'extension veillent seulement à ce que chaque choix soit bien prononcé, avec les noms de Commander.

### Arborescence

Ctrl+F8 affiche l'arborescence des dossiers dans le panneau actif. Vous vous y déplacez avec les flèches : Flèche droite ouvre une branche fermée et Flèche gauche ferme une branche ouverte, comme dans toute arborescence classique.

Alt+F10 ouvre une fenêtre séparée avec l'arborescence. Ici toutes les branches sont ouvertes d'emblée et ne se ferment pas ; avec les flèches, vous entendez le nom du dossier et son niveau.

## Onglets de dossiers

Depuis la version 6.0 (2003), Total Commander a aussi des onglets dans ses panneaux, comme ceux que vous connaissez depuis des années dans les navigateurs web et d'autres programmes. Cela élargit beaucoup les possibilités : vous n'êtes plus limité à deux dossiers, gauche et droite, mais pouvez en avoir presque autant que vous voulez dans des onglets, ce qui est très pratique pour un travail plus intensif.

En plus de toutes les commandes de Commander pour les onglets, vous pouvez utiliser avec les scripts ou l'extension ces raccourcis :

- Ctrl+1 à Ctrl+9 : passer à l'onglet portant ce numéro. Pressé deux fois rapidement : vous entendez aussi son chemin. Si vous appuyez sur Ctrl+4 avec seulement trois onglets ouverts, vous entendez "Non disponible".
- Ctrl+Tab, Ctrl+Maj+Tab : onglet suivant et précédent, en boucle.
- Alt+Maj+T : l'onglet ouvert, par exemple "Onglet 2 sur 3", et son chemin. Pressé deux fois rapidement : le menu des onglets, que Total Commander n'ouvre sinon que par un clic droit.

Les onglets verrouillés se reconnaissent au signe * dans leur nom ; ne désactivez donc pas cette option dans la configuration (Onglet de répertoire).

Toutes les actions sur les onglets (ouverture, fermeture, changement) sont annoncées.

### Liste des onglets et historique des dossiers

Ctrl+Maj+A ouvre la liste des onglets, et Alt+Flèche bas l'historique des dossiers. À l'ouverture, vous entendez "Onglets" ou "Historique des dossiers". Les flèches lisent l'élément, même s'il est identique au précédent. Entrée ouvre l'élément, Échap ferme la liste.

- Liste des onglets : l'élément et sa position dans sa partie, par exemple "Documents, 2 sur 4". En entrant dans les onglets fermés, vous entendez l'intitulé de Total Commander "Onglets récemment fermés", et au retour "Onglets".
- Historique des dossiers : la partie haute contient les dossiers les plus visités, avec le nombre de visites. La partie basse contient les dossiers récents. En passant d'une partie à l'autre, vous entendez "Les plus visités" ou "Récents". La position n'est pas dite, car l'historique est plus long que la fenêtre.

Page précédente et Page suivante sautent entre les groupes de ces listes.

## Petites commandes

### Recherche rapide

La recherche rapide, semblable au saut par première lettre dans l'Explorateur Windows, démarre dès que vous tapez le nom de l'élément cherché. Contrairement à l'Explorateur, où vous avez peu de temps, un champ de saisie s'ouvre ici et vous n'avez pas à vous presser. Plus vous tapez de caractères, moins il reste d'éléments dans le panneau. Échap ferme le champ de recherche, et Flèche haut et Flèche bas choisissent un résultat. Vous quittez la liste des résultats par l'élément "..", avec Retour arrière ou avec Alt+Flèche gauche.

### Ligne de commande

Total Commander a sa propre ligne de commande, pour ne pas avoir à ouvrir sans cesse l'invite de commandes de Windows ou PowerShell. Vous y accédez avec Flèche gauche ou droite et y tapez ou collez des commandes.

Alt+F8 : l'historique de la ligne de commande.

En entrant dans Total Commander et en revenant d'un dialogue, vous entendez seulement "Total Commander", pas le titre complet avec le nom d'utilisateur et le titulaire de la licence. La commande habituelle de votre lecteur d'écran pour le titre de la fenêtre donne toujours le titre complet.

## Dialogues

Grâce aux scripts et à l'extension, tous les dialogues (copie, compression, transfert FTP et autres) sont lus correctement. Vous lisez un dialogue entier avec Insert+B, et le résumé de la progression d'une copie avec Insert+Page suivante dans JAWS ou NVDA+Fin dans NVDA.

Pendant la copie, le déplacement ou la suppression, le lecteur d'écran annonce de lui-même toutes les 25 secondes le fichier en cours et le pourcentage total.

## Lister (F3)

- Toutes les commandes et tous les résultats sont prononcés.
- Pour lire des fichiers texte avec les flèches, le curseur de texte doit être activé (F6 l'active et le désactive).
- La position dans le fichier : Insert+Page suivante dans JAWS, NVDA+Fin dans NVDA.
- Plus et moins agrandissent ou réduisent la police, avec une annonce et un son ; Ctrl+0 rétablit la taille enregistrée.

## Guides rapides

### Renommage multiple

1. Dans le panneau, sélectionnez les fichiers à renommer.
2. Ctrl+M ouvre l'Outil Renommer (par lots).
3. Dans le champ "Masque p.renom. : nom fichier", tapez la nouvelle forme du nom. [N] est l'ancien nom et [C] un compteur ; par exemple "Vacances [C]" donne Vacances 1, Vacances 2, et ainsi de suite.
4. Si besoin, tapez dans les champs "Chercher" et "Remplacer par" ce qu'il faut remplacer dans les noms.
5. Alt+Maj+V ouvre un aperçu de tous les anciens et nouveaux noms. Vérifiez-les et revenez avec Échap.
6. Allez avec Tab jusqu'au bouton Démarrer ! et appuyez sur Entrée.
7. Si le résultat ne vous convient pas, le bouton Défaire rétablit les anciens noms.

### Synchroniser les répertoires

1. Ouvrez un dossier dans le panneau gauche et un autre dans le panneau droit.
2. Dans le menu Commandes, choisissez Synchroniser (apparier) les répertoires.
3. Si vous le souhaitez, cochez Sous-répertoires, Par contenu ou Asymétrique.
4. Appuyez sur le bouton Comparer.
5. Parcourez les résultats avec les flèches. Pour chaque fichier, vous entendez ce qu'il va lui arriver, et la barre d'espace change l'action.
6. Alt+Maj+V ouvre un aperçu : ce qui sera copié, supprimé ou ignoré, avec les chiffres.
7. Le bouton Apparier ouvre un dialogue avec les sens de copie ; la confirmation lance la synchronisation.

### Comparer le contenu de fichiers

1. Placez le curseur sur un fichier dans le panneau gauche et sur l'autre dans le panneau droit, ou sélectionnez deux fichiers dans le même panneau.
2. Dans le menu Fichiers, choisissez Comparer par contenu.
3. Vous entendez les deux fichiers et le nombre de différences.
4. Les boutons Différence suivante et Différence précédente passent d'une différence à l'autre. Avec NVDA : vous entendez la ligne du fichier gauche, puis du droit. Avec JAWS : les lignes ne s'entendent qu'en Mode Édition, et en dehors seulement la ligne d'état, car on ne peut pas y savoir quelle différence est la courante.
5. Alt+Maj+V ouvre un aperçu de toutes les différences, avec les deux lignes et ce qui diffère dans la ligne.
6. Pour copier des lignes d'un côté à l'autre, activez le Mode Édition, allez à la ligne et copiez-la avec "Copier ->" ou "Copier <-". Les modifications sont enregistrées à la fermeture de la fenêtre.

## Informations sur le système (menu Commandes)

- Avec JAWS : Insert+B lit la fenêtre, et la virtualisation de fenêtre de JAWS (Insert+Alt+W) montre toutes les données.
- Avec NVDA : les données de l'onglet choisi sont lues à l'ouverture et à chaque changement d'onglet, ligne par ligne, et Alt+Maj+V les montre dans une fenêtre virtuelle.

## Limites connues

La création et la modification de colonnes personnalisées ne sont pas encore possibles, car la touche Tab n'atteint pas certains champs de ce dialogue. Nous essaierons de le résoudre dans une prochaine version.
