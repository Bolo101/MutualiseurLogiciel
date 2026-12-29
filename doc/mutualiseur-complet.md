---
pagetitle: "Mutualiseur Logiciel — Dossier complet"
lang: fr
---

<div class="cover"><img src="images/couverture.svg" alt="Mutualiseur Logiciel"></div>

# Sommaire

::: sommaire
- [1. Le besoin](#besoin)
- [2. L’objectif](#objectif)
- [3. L’analogie du couteau suisse](#analogie)
- [4. Utiliser la borne](#usage)
- [5. Les quatre outils](#outils)
- [6. Toutes les fonctionnalités](#fonctions)
- [7. Administration](#admin)
- [8. Protections](#securite)
- [9. Sous le capot](#capot)
- [10. Construire et déployer](#deploiement)
- [11. Points de vigilance](#vigilance)
- [12. Libre et gratuit](#libre)
:::

## 1. Le besoin {#besoin .page}

Cloner un disque, effacer un support, sauvegarder un vieux PC, contrôler une clé USB : ces opérations reviennent souvent, et chacune demande d’habitude **son outil, sa clé de démarrage et son savoir-faire**.

![](images/comparaison.svg)

## 2. L’objectif {#objectif .page}

Réunir sur **un seul poste** quatre opérations courantes sur les disques et les clés USB, pour qu’elles soient réalisables **sans ligne de commande**, avec un seul mot de passe d’administration.

![](images/ensemble.svg)

::: kpis
<div><b>4 → 1</b><span>poste de travail pour quatre opérations</span></div>
<div><b>1</b><span>mot de passe d’administration</span></div>
<div><b>0</b><span>commande à taper pour l’utilisateur</span></div>
:::

## 3. L’analogie du couteau suisse {#analogie .page}

Le Mutualiseur est un **couteau suisse** : plusieurs outils réunis dans un seul objet, chacun gardant sa fonction. On n’ouvre que la lame dont on a besoin.

Comme sur un couteau suisse, chaque outil reste complet : les quatre logiciels peuvent aussi être installés et utilisés **seuls**.

![](images/couteau.svg)

## 4. Utiliser la borne {#usage .page}

![](images/parcours.svg)

![](images/gui.png){.capture}

*Le menu principal.*

## 5. Les quatre outils {#outils .page}

| Besoin | Outil | Résultat |
|---|---|---|
| Remplacer ou dupliquer un disque | shadowClone | Un disque identique |
| Céder ou recycler un support | e-Broyeur | Un support effacé, avec rapport |
| Conserver ou diffuser un PC | VirtuPack | Une machine virtuelle |
| Recevoir une clé extérieure | Bastion Antiviral | Un verdict avant usage |

### Cloner

On branche le disque d’origine sur le port « source » et le disque neuf sur le port « destination », puis on confirme.

### Effacer

On sélectionne les supports et la méthode. Un rapport PDF garde la trace de l’opération.

### Virtualiser

Le disque d’un PC devient un fichier que l’on démarre comme une machine virtuelle.

### Analyser

La clé est examinée en lecture seule, dans un environnement isolé, avant d’entrer dans le système d’information.

## 6. Toutes les fonctionnalités {#fonctions .page}

![](images/fonctions.svg)

| Domaine | Fonctionnalités |
|--------------------|--------------------------------------------------------|
| Menu | Plein écran, quatre boutons, retour automatique après fermeture d’un outil |
| Clonage | Ports source et destination mémorisés, copie bit à bit, vérification en option, journaux et PDF |
| Effacement | Passes multiples ou effacement cryptographique, formatage, table de partitions, rapport PDF |
| Virtualisation | QCOW2 compressé, redimensionnement, formats VMDK, VDI, VHDX et RAW, chiffrement LUKS, export |
| Antivirus | ClamAV et YARA (Avast en option), bac à sable, lecture seule, rapports, supports validés |
| Administration | Activation des outils, réseau, mise à jour, changement de mot de passe, redémarrage, arrêt |
| Déploiement | ISO live ou installation sur disque, paquets `.deb`, variantes avec ou sans Avast |

## 7. Administration {#admin .page}

Le bouton **Administration** est protégé par un mot de passe de **8 caractères minimum**, défini au premier démarrage et commun à la borne et aux quatre outils.

| Action | Effet |
|---|---|
| Activer ou désactiver | Un outil désactivé est grisé dans le menu |
| Réseau | État des interfaces, Wi-Fi, adresse automatique ou fixe |
| Mise à jour | Actualisation puis mise à niveau de Debian, progression affichée |
| Mot de passe | Le changement vaut pour les cinq logiciels |
| Alimentation | Redémarrer ou éteindre la borne |

## 8. Protections {#securite .page}

![](images/securite.svg)

L’utilisateur ne dispose ni d’un bureau, ni d’un terminal, ni d’une console texte. La modification des options de démarrage est verrouillée. Il reste conseillé de protéger le BIOS ou l’UEFI et de désactiver le démarrage sur un autre support.

## 9. Sous le capot {#capot .page}

Chaque outil est installé par son propre paquet Debian, et le menu les lance à la demande.

![](images/architecture.svg)

## 10. Construire et déployer {#deploiement .page}

![](images/avast.svg)

```bash
git clone -b package https://github.com/Bolo101/MutualiseurLogiciel.git
cd MutualiseurLogiciel
make              # ISO avec Avast, pour son propre usage
make no-avast     # ISO distribuable
```

| Commande | Résultat |
|---|---|
| `make full` | Les 7 ISO, avec Avast dans le mutualiseur et l’antivirus |
| `make full-no-avast` | Les 7 ISO sans Avast |
| `make bastion`, `shadowclone`, `ebroyeur`, `virtupack` | Un outil seul |
| `make doc` | Ces documents, dans `doc/pdf/` |

## 11. Points de vigilance {#vigilance .page}

- Le **clonage et l’effacement détruisent** les données du disque de destination : vérifier la sélection.
- Sur SSD, un effacement logiciel peut laisser des zones hors d’atteinte.
- Aucun antivirus ne détecte tout.
- En mode live, rien n’est conservé : le mot de passe est redemandé à chaque démarrage.
- La mise à jour intégrée concerne Debian ; les quatre outils se mettent à jour par une nouvelle ISO ou de nouveaux paquets.
- Une image contenant Avast ne doit pas être redistribuée sans l’accord de l’éditeur.

## 12. Libre et gratuit {#libre .page}

::: libre
**Logiciel libre et gratuit.** Le Mutualiseur est distribué sous licence [GNU GPL v3](https://www.gnu.org/licenses/gpl-3.0.fr.html) ou ultérieure : aucune licence à acheter, et son code peut être utilisé, étudié, modifié et partagé. **Avast est un composant facultatif et propriétaire** : il demande sa propre licence.
:::

| Pour qui | Ce que cela apporte |
|---|---|
| L’organisation | Un seul poste à préparer et à maintenir |
| Le technicien | Une interface au lieu de quatre procédures |
| L’utilisateur | Des boutons explicites, sans risque d’accéder au système |
