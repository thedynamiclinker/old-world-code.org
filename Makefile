.PHONY: db
db:
	@printf '%s\n' '{"version":1,"kind":"website","path":"site/index.html","url":"https://old-world-code.org/"}'

CPYTHON ?= ../../old-world-code/cpython
.PHONY: ceval
ceval:
	python3 tools/ceval.py "$(CPYTHON)/src/ceval.c"
