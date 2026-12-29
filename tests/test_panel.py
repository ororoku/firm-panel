import pandas as pd
import pytest

from firm_panel.panel import build_panel, summarize_panel


@pytest.fixture
def firms() -> pd.DataFrame:
    # two firms with the same nominal values in different industries
    return pd.DataFrame(
        {
            "firm_id": ["US1", "US2", "US2"],
            "year": [2017, 2017, 2018],
            "naics4": ["3254", "9999", "9999"],
            "revenue": [100, 100, 100],
            "rd_expense": [10, 10, 10],
        }
    )


@pytest.fixture
def patents() -> pd.DataFrame:
    return pd.DataFrame(
        {
            "pat_id": ["P1", "P2", "P3"],
            "firm_id": ["US1", "US1", "US2"],
            "year": [2017, 2017, 2017],
            "cites_paper": [1, 0, 0],
        }
    )


@pytest.fixture
def ppi() -> pd.DataFrame:
    # no price index for industry 9999
    return pd.DataFrame({"naics4": ["3254"], "year": [2017], "value": [2.0]})


def test_panel_keeps_only_firm_years_with_patents(firms, patents, ppi):
    panel = build_panel(firms, patents, ppi, 2017, 2018)
    assert panel[["firm_id", "year"]].values.tolist() == [["US1", 2017], ["US2", 2017]]
    assert panel["paper_flg"].tolist() == [1, 0]


def test_period_includes_both_ends(firms, patents, ppi):
    assert len(build_panel(firms, patents, ppi, 2017, 2017)) == 2
    assert len(build_panel(firms, patents, ppi, 2018, 2018)) == 0


def test_missing_deflator_affects_levels_but_not_ratios(firms, patents, ppi):
    panel = build_panel(firms, patents, ppi, 2017, 2018).set_index("firm_id")
    assert panel.loc["US1", "real_revenue"] == pytest.approx(50)
    assert pd.isna(panel.loc["US2", "real_revenue"])
    assert panel.loc["US1", "rd_intensity"] == pytest.approx(0.1)
    assert panel.loc["US2", "rd_intensity"] == pytest.approx(0.1)


def test_summary_counts_missing_real_revenue(firms, patents, ppi):
    panel = build_panel(firms, patents, ppi, 2017, 2018)
    summary = summarize_panel(panel, "year")
    assert summary["firm_years"].tolist() == [2]
    assert summary["n_real_revenue"].tolist() == [1]
