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
# Mêmes ensembles, avec le mutualiseur et l'antivirus sans Avast
ISO64_NA := mutualiseur-no-avast shadowclone ebroyeur virtupack bastion-no-avast
NOAVAST := no-avast mutualiseur-no-avast bastion-no-avast full-no-avast full64-no-avast

.DEFAULT_GOAL := mutualiseur
.PHONY: all full full64 full32 $(ISO64) $(ISO32) $(NOAVAST) check-mounts clean distclean help
# Une seule construction live-build à la fois, même avec « make -j »
.NOTPARALLEL:

all: mutualiseur
full: full64 full32
full64: $(ISO64)
full32: $(ISO32)
full-no-avast: full64-no-avast full32
full64-no-avast: $(ISO64_NA)
no-avast: mutualiseur-no-avast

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
@if [ "$(4)" = 0 ] && ! grep -q WITH_AVAST "$(SRC)/$(1)/$(2)/$(3)"; then \
	echo "ERREUR : le script de la branche $(BRANCH) ne sait pas exclure Avast"; exit 1; \
fi
cd "$(SRC)/$(1)/$(2)" && $(SUDO) env WITH_AVAST=$(4) bash $(3)
$(SUDO) mv $(SRC)/$(1)/$(2)/*.iso "$(OUT)/"
endef

# $(1) : 1 avec Avast, 0 sans
define build_mutualiseur
@echo "=== Mutualiseur logiciel (WITH_AVAST=$(1)) ==="
@mkdir -p "$(OUT)"
$(SUDO) rm -f borne-multiservices-*.iso
$(SUDO) env WITH_AVAST=$(1) bash forgeIsoMenu64.sh
$(SUDO) mv borne-multiservices-*.iso "$(OUT)/"
endef

mutualiseur:
	$(call build_mutualiseur,1)

mutualiseur-no-avast:
	$(call build_mutualiseur,0)

shadowclone:
	$(call build_unit,shadowClone,iso,forgeIso.sh)

ebroyeur:
	$(call build_unit,e-Broyeur,iso/iso-64-bits,forgeIso64.sh)

virtupack:
	$(call build_unit,VirtuPack,iso/iso-64-bits,forgeIso64.sh)

bastion:
	$(call build_unit,Bastion-Antiviral,iso,forgeIso64.sh,1)

bastion-no-avast:
	$(call build_unit,Bastion-Antiviral,iso,forgeIso64.sh,0)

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
	$(SUDO) rm -rf debian-live-build debian-live-build-no-avast repos-src "$(SRC)"

distclean: clean
	$(SUDO) rm -rf "$(OUT)"

help:
	@echo "make                   ISO du mutualiseur, avec Avast"
	@echo "make no-avast          ISO du mutualiseur, sans Avast"
	@echo "make bastion           ISO de l'antivirus, avec Avast"
	@echo "make bastion-no-avast  ISO de l'antivirus, sans Avast"
	@echo "make shadowclone       ISO du cloneur"
	@echo "make ebroyeur          ISO d'e-Broyeur 64 bits (ebroyeur32 : 32 bits)"
	@echo "make virtupack         ISO de VirtuPack 64 bits (virtupack32 : 32 bits)"
	@echo "make full              les 7 ISO, avec Avast"
	@echo "make full-no-avast     les 7 ISO, sans Avast"
	@echo "make -k full           continue même si une ISO échoue"
	@echo "make clean             supprime les dossiers de travail"
	@echo "make distclean         clean, puis supprime les ISO"