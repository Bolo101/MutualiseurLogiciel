# Relais : les constructions sont définies dans ISOs/makefile
TARGETS := all mutualiseur shadowclone ebroyeur virtupack bastion \
           ebroyeur32 virtupack32 full full64 full32 clean distclean help \
           no-avast mutualiseur-no-avast bastion-no-avast full-no-avast full64-no-avast

.DEFAULT_GOAL := mutualiseur
.PHONY: $(TARGETS) doc doc-clean
.NOTPARALLEL:

$(TARGETS):
	@$(MAKE) -C ISOs $@

# Documentation : PDF générés dans doc/pdf/
doc:
	@$(MAKE) -C doc

doc-clean:
	@$(MAKE) -C doc clean