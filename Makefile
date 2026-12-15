all:

format:
	@echo "Fixing lint and formatting with ruff"
	uv run ruff check --fix --exit-zero
	uv run ruff format

ruff:
	@echo "Running ruff"
	uv run ruff format --check
	uv run ruff check

mypy:
	@echo "Running mypy"
	uv run mypy .

lint-all: ruff mypy

test:
	@echo "Running tests"
	uv run pytest --cov-report=html --cov=birdeyepy/ tests/

sphinx:
	@echo "Building sphinx documentation"
	uv run sphinx-build -M html docs/source/ docs/build/

audit:
	@echo "Auditing locked dependencies with pip-audit"
	@# --disable-pip works because the export pins and hashes every package; the temp file lives outside the repo
	@tmp="$$(mktemp)"; \
	uv export --locked --all-groups --no-emit-project -q -o "$$tmp" && \
	uvx pip-audit==2.10.1 -r "$$tmp" --disable-pip; \
	status=$$?; rm -f "$$tmp"; exit $$status
