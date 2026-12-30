HUGO ?= $(if $(wildcard .tools/hugo),.tools/hugo,hugo)
FLAGS = --cleanDestinationDir --printPathWarnings --panicOnWarning

.PHONY: preview build test
preview:
	mkdir -p drafts/professional drafts/personal
	$(HUGO) $(FLAGS) --config hugo.toml,preview.toml

build:
	$(HUGO) $(FLAGS) --config hugo.toml

test: preview build
	python3 tests/check.py "$(HUGO)"
