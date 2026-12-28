# Relais : les constructions sont définies dans ISOs/makefile
TARGETS := all mutualiseur shadowclone ebroyeur virtupack bastion \
           ebroyeur32 virtupack32 full full64 full32 clean distclean help

.DEFAULT_GOAL := mutualiseur
.PHONY: $(TARGETS)
.NOTPARALLEL:

$(TARGETS):
	@$(MAKE) -C ISOs $@