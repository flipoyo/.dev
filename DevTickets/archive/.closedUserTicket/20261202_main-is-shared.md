Request from the owner, 2026-12-02, after a discussion with collaborators, made in conversation and written down here (TICKETLIFECYCLE §6). The owner's words, in French:

"Après discussion avec mes collaborateur project-name_main est une grosse erreur car cela revient à avoir une librairie dédiée à un projet. Il faut donc corriger les specs et assumer le statut de la branche main comme inaltérable en fonction du projet-name. Si une lib est sur main, elle ne crée pas la branche project-name_main. Vérifie tout ce qui va à l'encontre dans cgitsync et pourquoi cette modif avait été introduite. C'est un gros ticket puis reprends merge avec l'exception main pour les parent. Attention pas de modification de stratégie pour les private repo. Reprends les tickets et la roadmap cgitsync et cawaqs. Par ex libprint main est partagée entre cawaqs main et prose-pa main. On ne veut pas cawaqs_main et prose-pa_main, seulement main"

The rule, in the owner's words (answer through AskUserQuestion, the same day):

"si un projet est sur default_branch0 alors chaque repo_parent est par default sur project-name_default_branch avec default_branch initialisée à default_branch0 si default_branch0 != main. Si default_branch0 == main alors repo_parent est sur main. Dans le cas où le champ default_branch est déclaré pour repo parent, on suit la règle d'exclusion du prefix project-name, au cas ou default_branch = main, sinon logique project-name_branch. Les branches des leafs suivent parent-repos"

Confirmed as: D is the default_branch declared on the entry, else the project's branch; the repository is on main when D is main, else on <project>_D; a leaf follows its parent repository; private repositories are unchanged. Other answers: MergeIntoOpenLine comes back on the HTBS roadmap, before CaWaQS's merge; a shared repository that still holds an old <project> branch is reported, and nothing is touched.

Carried into SharedMainBranch and MergeIntoOpenLine (HTBS roadmap) and into CaWaQS's MainMergeReadiness, MergeRehearsal and Merge4XIntoMain. It replaces the request strict-derived-branch of the same day, whose ticket StrictDerivedBranch is dropped.
