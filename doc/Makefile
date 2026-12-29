# Génère les PDF dans pdf/ à partir des fichiers Markdown (nécessite Nix)
OUT  := pdf
DOCS := mutualiseur-complet mutualiseur-synthese mutualiseur-public carte-mentale
PDFS := $(DOCS:%=$(OUT)/%.pdf)

.PHONY: all complet synthese public carte clean

all: $(PDFS)
complet: $(OUT)/mutualiseur-complet.pdf
synthese: $(OUT)/mutualiseur-synthese.pdf
public: $(OUT)/mutualiseur-public.pdf
carte: $(OUT)/carte-mentale.pdf

$(OUT):
	mkdir -p $(OUT)

# $(1) document   $(2) feuille de style propre au document
define regle
$(OUT)/$(1).pdf: $(1).md styles/theme.css styles/$(2).css shell.nix $$(wildcard images/*) | $(OUT)
	nix-shell --run 'pandoc $(1).md -o $(OUT)/$(1).pdf --pdf-engine=weasyprint --css=styles/theme.css --css=styles/$(2).css'
endef

$(eval $(call regle,mutualiseur-complet,complet))
$(eval $(call regle,mutualiseur-synthese,synthese))
$(eval $(call regle,mutualiseur-public,public))
$(eval $(call regle,carte-mentale,carte))

clean:
	rm -rf $(OUT)
