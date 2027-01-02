#!/bin/bash
# Construit mutualiseur-logiciel_<version>_all.deb.
# Usage : ./build-deb.sh [dossier_de_sortie]   (à placer à côté de menu_selector/)
set -e
OUT=$(realpath "${1:-$(dirname "$0")}")
cd "$(dirname "$0")"
VERSION=1.1
APP=mutualiseur-logiciel

for f in main.py gui_interface.py admin_interface.py system_admin.py secure_credentials.py; do
    [ -f "menu_selector/$f" ] || { echo "ERREUR : menu_selector/$f introuvable" >&2; exit 1; }
done

B=$(mktemp -d)
trap 'rm -rf "$B"' EXIT
mkdir -p "$B/DEBIAN" "$B/usr/bin" "$B/usr/lib/$APP"
cp menu_selector/*.py "$B/usr/lib/$APP/"
printf '#!/bin/sh\nexec python3 -B /usr/lib/%s/main.py "$@"\n' "$APP" > "$B/usr/bin/mutualiseur"

cat > "$B/DEBIAN/control" << CTRL
Package: $APP
Version: $VERSION
Architecture: all
Maintainer: zkBolo
Depends: python3, python3-tk, sudo, network-manager
Suggests: disk-cloner, ebroyeur, virtupack, bastion-antivirus
Description: Menu de selection des logiciels de la borne
CTRL

chmod -R u=rwX,go=rX "$B"
chmod 755 "$B/usr/bin/mutualiseur"

# Licence GPL jointe au paquet
install -d -m 755 "$B/usr/share" "$B/usr/share/doc" "$B/usr/share/doc/mutualiseur-logiciel"
install -m 644 LICENSE "$B/usr/share/doc/mutualiseur-logiciel/copyright"

dpkg-deb --build --root-owner-group "$B" "$OUT/${APP}_${VERSION}_all.deb"