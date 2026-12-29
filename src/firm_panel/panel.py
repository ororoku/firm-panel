from pathlib import Path

import pandas as pd

from firm_panel.schemas import GDPDeflatorSchema, PPISchema


def load_table(path: Path, schema) -> pd.DataFrame:
    table = pd.read_csv(path, dtype={"naics4": str})
    return schema.validate(table, lazy=True)


def load_deflator(data_dir: Path, source: str) -> pd.DataFrame:
    if source == "ppi":
        return load_table(data_dir / "ppi.csv", PPISchema)
    if source == "gdp":
        return load_table(data_dir / "gdp_deflator.csv", GDPDeflatorSchema)
    raise ValueError(f"unknown deflator_source: {source}")


def summarize_patents(patents: pd.DataFrame) -> pd.DataFrame:
    """Flag firm-years with at least one patent that cites a scientific paper."""
    return patents.groupby(["firm_id", "year"], as_index=False).agg(
        paper_flg=("cites_paper", "max")
    )


def add_real_revenue(panel: pd.DataFrame, deflator: pd.DataFrame) -> pd.DataFrame:
    # PPI varies by industry and year, the GDP deflator only by year
    keys = ["naics4", "year"] if "naics4" in deflator else ["year"]
    panel = panel.merge(deflator, on=keys, how="left", validate="many_to_one")
    panel["real_revenue"] = panel["revenue"] / panel["value"]
    return panel.drop(columns="value")


def build_panel(
    firms: pd.DataFrame,
    patents: pd.DataFrame,
    deflator: pd.DataFrame,
    start_year: int,
    end_year: int,
) -> pd.DataFrame:
    firms = firms[firms["year"].between(start_year, end_year)]
    # keep only firm-years with at least one patent, because the flag needs patents
    panel = firms.merge(
        summarize_patents(patents),
        on=["firm_id", "year"],
        how="inner",
        validate="one_to_one",
    )
    panel["rd_intensity"] = panel["rd_expense"] / panel["revenue"]
    return add_real_revenue(panel, deflator)


def summarize_panel(panel: pd.DataFrame, group_by: str) -> pd.DataFrame:
    return panel.groupby(group_by, as_index=False).agg(
        firm_years=("firm_id", "size"),
        n_real_revenue=("real_revenue", "count"),
        real_revenue=("real_revenue", "mean"),
        rd_intensity=("rd_intensity", "mean"),
    )
