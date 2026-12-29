# Relais : les constructions sont définies dans ISOs/makefile
TARGETS := all mutualiseur shadowclone ebroyeur virtupack bastion \
           ebroyeur32 virtupack32 full full64 full32 clean distclean \
           no-avast mutualiseur-no-avast bastion-no-avast full-no-avast full64-no-avast

.DEFAULT_GOAL := mutualiseur
.PHONY: $(TARGETS) doc doc-clean
.NOTPARALLEL:

$(TARGETS):
	@$(MAKE) -C ISOs $@

# Documentation : PDF générés dans doc/pdf/ (nécessite Nix)
DOC_TARGETS := doc-complet doc-synthese doc-public doc-carte
.PHONY: $(DOC_TARGETS) check-doc help

check-doc:
	@test -f doc/Makefile || { echo "ERREUR : doc/Makefile introuvable, copiez le dossier doc/ à la racine"; exit 1; }

doc: check-doc
	@$(MAKE) -C doc

$(DOC_TARGETS): doc-%: check-doc
	@$(MAKE) -C doc $*

doc-clean: check-doc
	@$(MAKE) -C doc clean

# Aide : celle des ISO, puis celle de la documentation
help:
	@$(MAKE) -s --no-print-directory -C ISOs help
	@echo ""
	@echo "make doc               les 4 PDF dans doc/pdf/"
	@echo "make doc-complet       dossier complet"
	@echo "make doc-synthese      synthèse (3 pages)"
	@echo "make doc-public        une page, public non technique"
	@echo "make doc-carte         carte mentale"
	@echo "make doc-clean         supprime doc/pdf/"