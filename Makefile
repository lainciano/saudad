PY ?= python3
.PHONY: test lint build sheet sheet-symbolic templates palette install uninstall all
all: lint build sheet
test:      ; $(PY) -m pytest -q
lint:      ; $(PY) tools/lint.py
build:     ; $(PY) tools/build.py
sheet:     ; $(PY) tools/contact_sheet.py
templates: ; $(PY) tools/make_templates.py
palette:   ; $(PY) tools/export_palette.py
install: build ; ./install.sh --user
uninstall: ; ./install.sh --user --uninstall

sheet-symbolic:
	python3 tools/contact_sheet.py --symbolic
