GRAPHARCH ?= grapharch
OUTPUT_ROOT ?= output/grapharch

.PHONY: all docs-build
all: docs-build

docs-build:
	$(GRAPHARCH) build --strict=warning --output "$(OUTPUT_ROOT)"
