install:
	pip install uv
	uv sync

run:
	@uv run python3 -m src

clean:
	@find -name "__pycache__" -exec rm -rf {} +
	@find -name ".mypy_cache" -exec rm -rf {} +
	@echo [*] Sucess [*]
	@echo All Cache is Cleared

lint:
	flake8 . --exclude=.venv
	mypy . \
	--exclude '\.venv' \
	--warn-return-any \
	--warn-unused-ignores \
	--ignore-missing-imports \
	--disallow-untyped-defs \
	--check-untyped-defs

debug:
	uv run python3 -m pdb