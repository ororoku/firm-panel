from pathlib import Path

import pandas as pd


def load_table(path: Path, schema) -> pd.DataFrame:
    table = pd.read_csv(path, dtype={"naics4": str})
    return schema.validate(table, lazy=True)


def summarize_patents(patents: pd.DataFrame) -> pd.DataFrame:
    """Flag firm-years with at least one patent that cites a scientific paper."""
    return patents.groupby(["firm_id", "year"], as_index=False).agg(
        paper_flg=("cites_paper", "max")
    )


def add_real_revenue(panel: pd.DataFrame, deflator: pd.DataFrame) -> pd.DataFrame:
    panel = panel.merge(
        deflator, on=["naics4", "year"], how="left", validate="many_to_one"
    )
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
