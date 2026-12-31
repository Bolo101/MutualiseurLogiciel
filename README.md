# Borne Multiservices (Mutualiseur de logiciels)

Une seule borne, quatre outils : un menu plein écran qui réunit le clonage de disques, l’effacement sécurisé, la virtualisation de PC et l’analyse antivirale de clés USB.

<div style="display: flex; align-items: center;">
  <img src="./img/gui.png" alt="GUI" width="600" style="margin-right: 20px;">
</div>

| Bouton | Logiciel | Ce qu’il fait |
|---|---|---|
| Cloneur de disque | [shadowClone](https://github.com/Bolo101/shadowClone) | Copie un disque USB sur un autre |
| Broyeur de disque | [e-Broyeur](https://github.com/Bolo101/e-Broyeur) | Efface un disque de façon sécurisée |
| Machine virtuelle | [VirtuPack](https://github.com/Bolo101/VirtuPack) | Transforme un PC physique en machine virtuelle |
| Antivirus USB | [Bastion Antiviral](https://github.com/Bolo101/Bastion-Antiviral) | Analyse des clés USB |

## Principe de fonctionnement

Le menu ne fait pas le travail lui-même : il lance le logiciel choisi, installé par son propre paquet `.deb`, puis réapparaît quand ce logiciel se ferme.

```mermaid
flowchart LR
    A[Démarrage de la borne] --> B[Menu plein écran]
    B --> C[Cloneur]
    B --> D[Broyeur]
    B --> E[VirtuPack]
    B --> F[Antivirus]
    C & D & E & F -->|fermeture| B
    B --> G[Administration protégée]
```

- **Des logiciels indépendants.** Chacun peut aussi être installé et utilisé seul.
- **Un seul mot de passe.** Sur cette borne, les cinq panneaux d’administration partagent le même (`/etc/kiosk-auth/admin.cred`). La construction de l’ISO met pour cela une même version de `secure_credentials.py` dans chaque application, sans modifier les dépôts.
- **Un kiosque fermé.** Pas de bureau, de terminal ni de console texte accessibles à l’utilisateur.

## Comment utiliser la borne

### Premier démarrage
La borne demande de définir le mot de passe administrateur (**8 caractères minimum**). En mode live, rien n’est conservé : il est redemandé à chaque démarrage. Sur une borne installée, faites ce premier démarrage vous-même.

### Au quotidien
1. Touchez le bouton de l’outil voulu.
2. Suivez l’écran du logiciel (voir son README).
3. Fermez le logiciel ou redémarrez la borne pour revenir au menu.

### Administration
Le bouton **Administration** permet de :

| Action | Détail |
|---|---|
| Activer ou désactiver les boutons | Un logiciel désactivé est grisé |
| Changer le mot de passe | Il change pour les cinq logiciels |
| Réseau | État des interfaces, Wi-Fi, adresse automatique (DHCP) ou fixe |
| Mise à jour | `apt-get update` puis `dist-upgrade`, avec la progression à l’écran. Ne coupez pas l’alimentation |
| Redémarrer ou éteindre | Agit réellement sur la machine |

La mise à jour concerne les paquets Debian. Les quatre logiciels, installés depuis des `.deb` locaux, se mettent à jour en reconstruisant l’ISO ou en installant un nouveau paquet. En mode live, une mise à jour est perdue au redémarrage.

## Construire l’ISO

Sur une machine Debian, avec une connexion Internet :

```bash
sudo apt install live-build xorriso syslinux isolinux syslinux-utils wget curl python3 unzip rsync git
```
```bash
git clone https://github.com/Bolo101/MutualiseurLogiciel.git
cd MutualiseurLogiciel
```

### Avec ou sans Avast

Aucune image contenant Avast n’est distribuée : **pour disposer de la version avec Avast, vous devez construire vous-même l’ISO** avec le script de ce dépôt, et posséder une licence Avast. L’ISO obtenue est réservée à votre usage : ne la redistribuez pas sans l’accord de l’éditeur.

| Commande (depuis la racine) | Résultat | Avast |
|---|---|---|
| `make` | ISO du mutualiseur | inclus |
| `make no-avast` | ISO du mutualiseur, distribuable | absent |
| `make bastion` | antivirus seul | inclus |
| `make bastion-no-avast` | antivirus seul | absent |
| `make shadowclone`, `ebroyeur`, `virtupack` | un logiciel seul, 64 bits | non concerné |
| `make ebroyeur32`, `virtupack32` | un logiciel seul, 32 bits | non concerné |
| `make full` | les 7 ISO | inclus dans le mutualiseur et l’antivirus |
| `make full-no-avast` | les 7 ISO | absent |

`make -k full` continue si une construction échoue. `make clean` supprime les dossiers de travail, `make distclean` supprime aussi les ISO.

Les images sans Avast portent le suffixe `-sans-avast`. Les images sont placées dans `ISOs/out/`. Le mutualiseur récupère la branche `package` des quatre dépôts et construit les cinq paquets. Les ISO individuelles sont construites par le script de chaque dépôt.

```bash
# /dev/sdX : la clé USB (vérifiez avec lsblk, son contenu sera effacé)
# pour la version sans Avast : ISOs/out/borne-multiservices-v1.1-sans-avast.iso
sudo dd if=ISOs/out/borne-multiservices-v1.1.iso of=/dev/sdX bs=4M status=progress conv=fsync
```

## Télécharger l'ISO

[**Télécharger borne-multiservices-v1.1-sans-avast.iso**](https://archive.org/download/Bolo101softwares/borne-multiservices-v1.1-sans-avast.iso) (archive.org, version sans Avast)

Empreintes SHA-256 :

```text
borne-multiservices-v1.1-sans-avast.iso : 2c1d761eef40bfe81516313edfca3477f47152e6d6886ef470d149449f336684
```

**Vérification.** Avant de copier une image sur une clé, vérifiez qu’elle n’a été ni altérée ni tronquée pendant le téléchargement. Lancez la commande dans le dossier où se trouve le fichier.

Sous Linux, la réponse attendue est `OK` :

```bash
echo "2c1d761eef40bfe81516313edfca3477f47152e6d6886ef470d149449f336684  borne-multiservices-v1.1-sans-avast.iso" | sha256sum -c
```

Sous Windows (PowerShell), la réponse attendue est `True` :

```powershell
(Get-FileHash borne-multiservices-v1.1-sans-avast.iso -Algorithm SHA256).Hash -eq "2c1d761eef40bfe81516313edfca3477f47152e6d6886ef470d149449f336684"
```

Si la vérification échoue, n’utilisez pas l’image et téléchargez-la de nouveau.

### Menu de démarrage

| Entrée | Effet |
|---|---|
| Démarrer | Mode live, sans rien modifier sur l’ordinateur |
| Installer sur le disque | Borne permanente. **Le disque choisi est effacé** |
| Sans échec (`nomodeset`) | En cas d’écran noir |

Les images 64 bits protègent le menu GRUB : le démarrage normal est libre, mais toute modification des options demande un mot de passe aléatoire, généré à la construction et conservé nulle part.

## Fichiers utiles

| Élément | Emplacement |
|---|---|
| Journal de session | `/var/log/kiosk-menu/session.log` |
| Boutons activés | `/etc/kiosk-menu/apps_state.json` |
| Mot de passe administrateur (haché, PBKDF2) | `/etc/kiosk-auth/admin.cred` |

## Contenu du dépôt

```text
makefile               relais vers ISOs/makefile
ISOs/                  makefile et construction des ISO
build-deb.sh           paquet du menu (mutualiseur-logiciel)
menu_selector/         menu, administration, réseau et mise à jour
```

## Licence

Copyright © 2026 Iglesias Guillaume

Ce projet est un logiciel libre distribué sous la [GNU General Public License](https://www.gnu.org/licenses/gpl-3.0.fr.html), version 3 ou toute version ultérieure (`GPL-3.0-or-later`). Vous pouvez l’utiliser, l’étudier, le modifier, le redistribuer et le vendre. Toute version modifiée que vous distribuez doit rester sous la même licence, avec son code source. Ce logiciel est fourni sans aucune garantie. Voir le fichier `LICENSE`.

**Avast est un composant facultatif et propriétaire**, non couvert par cette licence. Il reste soumis au [contrat de licence de son éditeur](https://www.avast.com/eula) et demande une licence valide. Les autres logiciels tiers conservent également leur propre licence.

![GPL v3](https://www.gnu.org/graphics/gplv3-88x31.png)