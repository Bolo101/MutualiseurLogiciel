---
pagetitle: "Mutualiseur Logiciel — Synthèse"
lang: fr
---

![](images/bandeau.svg)

## L’objectif

Réunir sur **un seul poste** quatre opérations courantes sur les disques et les clés USB, pour qu’elles soient réalisables **sans ligne de commande**, avec un seul mot de passe d’administration.

![](images/ensemble.svg)

## L’analogie du couteau suisse

Le Mutualiseur est un **couteau suisse** : plusieurs outils réunis dans un seul objet, chacun gardant sa fonction. On n’ouvre que la lame dont on a besoin.

![](images/couteau.svg)

![](images/parcours.svg)

::: libre
**Logiciel libre et gratuit.** Le Mutualiseur est distribué sous licence [GNU GPL v3](https://www.gnu.org/licenses/gpl-3.0.fr.html) ou ultérieure : aucune licence à acheter, et son code peut être utilisé, étudié, modifié et partagé. **Avast est un composant facultatif et propriétaire** : il demande sa propre licence.
:::

## Avant / après {.page}

![](images/comparaison.svg)

::: kpis
<div><b>4 → 1</b><span>poste de travail pour quatre opérations</span></div>
<div><b>1</b><span>mot de passe d’administration</span></div>
<div><b>0</b><span>commande à taper pour l’utilisateur</span></div>
:::

| Besoin | Outil | Résultat |
|---|---|---|
| Remplacer ou dupliquer un disque | shadowClone | Un disque identique |
| Céder ou recycler un support | e-Broyeur | Un support effacé, avec rapport |
| Conserver ou diffuser un PC | VirtuPack | Une machine virtuelle |
| Recevoir une clé extérieure | Bastion Antiviral | Un verdict avant usage |

![](images/securite.svg)

## Toutes les fonctionnalités {.page}

| Domaine | Fonctionnalités |
|--------------------|--------------------------------------------------------|
| Menu | Plein écran, quatre boutons, retour automatique après fermeture d’un outil |
| Clonage | Ports source et destination mémorisés, copie bit à bit, vérification en option, journaux et PDF |
| Effacement | Passes multiples ou effacement cryptographique, formatage, table de partitions, rapport PDF |
| Virtualisation | QCOW2 compressé, redimensionnement, formats VMDK, VDI, VHDX et RAW, chiffrement LUKS, export |
| Antivirus | ClamAV et YARA (Avast en option), bac à sable, lecture seule, rapports, supports validés |
| Administration | Activation des outils, réseau, mise à jour, changement de mot de passe, redémarrage, arrêt |
| Déploiement | ISO live ou installation sur disque, paquets `.deb`, variantes avec ou sans Avast |

## Construire et déployer

![](images/avast.svg)

## Points de vigilance

- Le **clonage et l’effacement détruisent** les données du disque de destination : vérifier la sélection.
- Sur SSD, un effacement logiciel peut laisser des zones hors d’atteinte.
- Aucun antivirus ne détecte tout.
- En mode live, rien n’est conservé : le mot de passe est redemandé à chaque démarrage.
- La mise à jour intégrée concerne Debian ; les quatre outils se mettent à jour par une nouvelle ISO ou de nouveaux paquets.
- Une image contenant Avast ne doit pas être redistribuée sans l’accord de l’éditeur.

::: conclusion
**Quatre outils, un seul écran : la bonne opération à portée de bouton.**
:::
