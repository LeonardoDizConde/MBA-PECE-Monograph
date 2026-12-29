# Instalado pelo setup-root SÓ quando o seu projeto ainda não tem um Makefile (se já tem, o setup
# acrescenta ao seu a linha "-include" de baixo). Todos os comandos do toolkit têm o prefixo
# "thesis:" (make thesis:help, make thesis:build:main, make thesis:update...), então nada aqui colide
# com alvos seus. Os comandos de verdade estão em thesis-toolkit/tools/make/thesis.mk.

-include thesis-toolkit/tools/make/thesis.mk

# Métricas do cap. 6 (fora do toolkit, para não serem sobrescritas na atualização)
UV ?= uv

.PHONY: python\:install metrics\:similarity metrics\:adjustments
python\:install: ## Instala as libs Python do pyproject.toml
	$(UV) sync

metrics\:similarity: ## Similaridade entre as versões dos agentes
	$(UV) run src/metrics/similarity.py

metrics\:adjustments: ## Motivo dos ajustes pedidos aos agentes
	$(UV) run src/metrics/adjustments.py
