# Project rules

## Commands

- Install: `poetry install`
- Test: `poetry run pytest`
- Run: `poetry run python main.py`

## Rules

- Do not edit files in `data/`.
- Put analysis conditions in `conf/`, not in the Python code.
- When you add a condition, keep the current results as the default.
- Pass `validate=` to every `merge`, and report changes in the number of firm-years.
- Add a test for every change in `src/`. Do not delete or weaken existing tests.
- Do not add a package without asking.
- Report the commands you ran and their results. Say so if a test failed or was not run.
