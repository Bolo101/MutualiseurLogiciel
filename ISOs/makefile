# =============================================================================
# Construction des images ISO : mutualiseur et logiciels individuels
# À lancer depuis le dossier ISOs/. Les images terminées sont placées dans out/.
# =============================================================================

GITHUB ?= https://github.com/Bolo101
BRANCH ?= package

SRC := $(CURDIR)/sources
OUT := $(CURDIR)/out

# sudo seulement si l'on n'est pas déjà root
SUDO := $(if $(filter 0,$(shell id -u)),,sudo)

ISO64 := mutualiseur shadowclone ebroyeur virtupack bastion
ISO32 := ebroyeur32 virtupack32

.DEFAULT_GOAL := mutualiseur
.PHONY: all full full64 full32 $(ISO64) $(ISO32) check-mounts clean distclean help
# Une seule construction live-build à la fois, même avec « make -j »
.NOTPARALLEL:

all: mutualiseur
full: full64 full32
full64: $(ISO64)
full32: $(ISO32)

# $(1) dépôt   $(2) dossier du script dans le dépôt   $(3) script
define build_unit
@echo "=== $@ : $(1) ($(3)) ==="
@if [ -d "$(SRC)/$(1)/.git" ]; then \
	git -C "$(SRC)/$(1)" fetch -q --depth 1 origin $(BRANCH) && git -C "$(SRC)/$(1)" checkout -qf FETCH_HEAD; \
else \
	git clone -q --depth 1 --branch $(BRANCH) $(GITHUB)/$(1).git "$(SRC)/$(1)"; \
fi
@mkdir -p "$(OUT)"
$(SUDO) rm -f $(SRC)/$(1)/$(2)/*.iso
cd "$(SRC)/$(1)/$(2)" && $(SUDO) bash $(3)
$(SUDO) mv $(SRC)/$(1)/$(2)/*.iso "$(OUT)/"
endef

mutualiseur:
	@echo "=== Mutualiseur logiciel ==="
	@mkdir -p "$(OUT)"
	$(SUDO) rm -f borne-multiservices-*.iso
	$(SUDO) bash forgeIsoMenu64.sh
	$(SUDO) mv borne-multiservices-*.iso "$(OUT)/"

shadowclone:
	$(call build_unit,shadowClone,iso,forgeIso.sh)

ebroyeur:
	$(call build_unit,e-Broyeur,iso/iso-64-bits,forgeIso64.sh)

virtupack:
	$(call build_unit,VirtuPack,iso/iso-64-bits,forgeIso64.sh)

bastion:
	$(call build_unit,Bastion-Antiviral,iso,forgeIso64.sh)

ebroyeur32:
	$(call build_unit,e-Broyeur,iso/iso-32-bits,forgeIso32.sh)

virtupack32:
	$(call build_unit,VirtuPack,iso/iso-32-bits,forgeIso32.sh)

# Une construction interrompue peut laisser /proc ou /dev montés dans le chroot :
# les supprimer détruirait des fichiers de la machine hôte
check-mounts:
	@if findmnt -rn -o TARGET | grep -q "^$(CURDIR)/"; then \
		echo "ERREUR : des montages subsistent sous $(CURDIR) :"; \
		findmnt -rn -o TARGET | grep "^$(CURDIR)/"; \
		echo "Démontez-les (sudo umount) puis relancez."; exit 1; \
	fi

# Supprime les dossiers de travail et les sources, conserve out/
clean: check-mounts
	$(SUDO) rm -rf debian-live-build repos-src "$(SRC)"

distclean: clean
	$(SUDO) rm -rf "$(OUT)"

help:
	@echo "make               ISO du mutualiseur"
	@echo "make shadowclone   ISO du cloneur seul"
	@echo "make ebroyeur      ISO d'e-Broyeur 64 bits"
	@echo "make virtupack     ISO de VirtuPack 64 bits"
	@echo "make bastion       ISO de l'antivirus"
	@echo "make ebroyeur32    ISO d'e-Broyeur 32 bits"
	@echo "make virtupack32   ISO de VirtuPack 32 bits"
	@echo "make full          les 7 ISO (5 en 64 bits, 2 en 32 bits)"
	@echo "make full64        les 5 ISO 64 bits"
	@echo "make full32        les 2 ISO 32 bits"
	@echo "make -k full       continue même si une ISO échoue"
	@echo "make clean         supprime les dossiers de travail"
	@echo "make distclean     clean, puis supprime les ISO"