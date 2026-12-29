import pandera.pandas as pa


class FirmYearSchema(pa.DataFrameModel):
    firm_id: str
    year: int
    naics4: str
    revenue: int = pa.Field(gt=0)
    rd_expense: int = pa.Field(ge=0)

    class Config:
        strict = True  # reject unknown columns
        unique = ["firm_id", "year"]


class PatentSchema(pa.DataFrameModel):
    pat_id: str = pa.Field(unique=True)
    firm_id: str
    year: int
    cites_paper: int = pa.Field(isin=[0, 1])

    class Config:
        strict = True


class PPISchema(pa.DataFrameModel):
    naics4: str
    year: int
    value: float = pa.Field(gt=0)  # 2017 = 1

    class Config:
        strict = True
        unique = ["naics4", "year"]


class GDPDeflatorSchema(pa.DataFrameModel):
    year: int = pa.Field(unique=True)
    value: float = pa.Field(gt=0)  # 2017 = 1

    class Config:
        strict = True
