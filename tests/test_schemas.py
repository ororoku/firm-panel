import pandas as pd
import pandera.pandas as pa
import pytest

from firm_panel.schemas import FirmYearSchema


def make_firms(**changes) -> pd.DataFrame:
    columns = {
        "firm_id": ["US1", "US1"],
        "year": [2016, 2017],
        "naics4": ["3254", "3254"],
        "revenue": [120, 150],
        "rd_expense": [24, 0],
    }
    return pd.DataFrame(columns | changes)


def test_valid_data_pass():
    FirmYearSchema.validate(make_firms())


@pytest.mark.parametrize(
    "changes",
    [
        {"year": [2016, 2016]},
        {"firm_id": ["US1", None]},
        {"revenue": [120, -150]},
        {"revenue": [120, None]},
        {"rd_expense": [24, -1]},
    ],
)
def test_invalid_data_are_rejected(changes):
    with pytest.raises(pa.errors.SchemaError):
        FirmYearSchema.validate(make_firms(**changes))
