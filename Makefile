.PHONY: build linkcheck serve
build: ; python3 scripts/build.py
linkcheck: ; python3 scripts/linkcheck.py
serve: ; python3 -m http.server 8000
