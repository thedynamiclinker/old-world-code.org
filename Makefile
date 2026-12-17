.PHONY: db
db:
	@printf '%s\n' '{"version":1,"kind":"website","path":"site/index.html","url":"https://old-world-code.org/"}'

CPYTHON ?= ../../old-world-code/cpython
.PHONY: python-source ceval
ceval: python-source
python-source:
	python3 tools/python-source.py "$(CPYTHON)/src"
