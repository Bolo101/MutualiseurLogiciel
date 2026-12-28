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
git clone -b package https://github.com/Bolo101/MutualiseurLogiciel.git
cd MutualiseurLogiciel
```

```bash
# depuis la racine du dépôt
make               # ISO du mutualiseur
make shadowclone   # ou : ebroyeur, virtupack, bastion (un logiciel seul, 64 bits)
make ebroyeur32    # ou : virtupack32
make full          # les 7 ISO : 5 en 64 bits et 2 en 32 bits
make -k full       # continue même si l’une échoue
make clean         # supprime les dossiers de travail
make distclean     # supprime aussi les ISO
```

Les images sont placées dans `ISOs/out/`. Le mutualiseur récupère la branche `package` des quatre dépôts et construit les cinq paquets. Les ISO individuelles sont construites par le script de chaque dépôt.

```bash
# /dev/sdX : la clé USB (vérifiez avec lsblk, son contenu sera effacé)
sudo dd if=ISOs/out/borne-multiservices-v1.1.iso of=/dev/sdX bs=4M status=progress conv=fsync
```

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

Ce projet est sous licence [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). Voir le fichier `LICENSE`.