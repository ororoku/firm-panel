# firm-panel

Sample project: build a firm-year panel from fictional financial and patent data.

## Setup

Requires Python 3.12 or 3.13 and Poetry 2.1.

```bash
poetry install
```

## Usage

```bash
poetry run python main.py                                # default conditions
poetry run python main.py period=early group_by=year     # change conditions
poetry run python main.py -m group_by=paper_flg,year     # run several conditions
poetry run python main.py deflator_source=gdp            # use the GDP deflator
poetry run pytest                                        # run tests
```

Results are saved in `outputs/` (single run) or `multirun/` (`-m`).

## Data

All files in `data/sample/` are fictional. Price indexes are 1 in 2017.

## License

MIT
