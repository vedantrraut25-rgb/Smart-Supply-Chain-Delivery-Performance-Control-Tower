"""Database connectivity and fast bulk staging loader for SmartSupplyChainDB."""

from __future__ import annotations

import os
from pathlib import Path
from urllib.parse import quote_plus
import pandas as pd
import pyodbc
from sqlalchemy import create_engine
from sqlalchemy.engine import Engine

ROOT_DIR = Path(__file__).resolve().parent.parent
DEFAULT_CLEAN_CSV = ROOT_DIR / "data" / "processed" / "clean_supply_chain.csv"
SERVER = os.getenv("SQL_SERVER", r"localhost\SQLEXPRESS")
DRIVER = os.getenv("SQL_DRIVER", "ODBC Driver 18 for SQL Server")


def build_odbc_str(database: str = "SmartSupplyChainDB") -> str:
    return (
        f"DRIVER={{{DRIVER}}};"
        f"SERVER={SERVER};"
        f"DATABASE={database};"
        "Trusted_Connection=yes;"
        "TrustServerCertificate=yes;"
    )


def get_engine(database: str = "SmartSupplyChainDB") -> Engine:
    params = quote_plus(build_odbc_str(database))
    return create_engine(
        f"mssql+pyodbc:///?odbc_connect={params}",
        fast_executemany=True,
    )


def get_connection(database: str = "SmartSupplyChainDB") -> pyodbc.Connection:
    return pyodbc.connect(build_odbc_str(database))


def read_sql_df(query: str, database: str = "SmartSupplyChainDB") -> pd.DataFrame:
    with get_connection(database) as conn:
        return pd.read_sql(query, conn)


def load_staging(csv_path: Path = DEFAULT_CLEAN_CSV, batch_size: int = 20000) -> int:
    """Truncate and bulk-load clean CSV into dbo.stg_DataCoSupplyChain via pyodbc fast_executemany."""
    df = pd.read_csv(csv_path)
    df["OrderDate"] = pd.to_datetime(df["OrderDate"]).dt.to_pydatetime()
    df["ShippingDate"] = pd.to_datetime(df["ShippingDate"]).dt.to_pydatetime()

    cols = list(df.columns)
    placeholders = ", ".join(["?"] * len(cols))
    col_list = ", ".join(f"[{c}]" for c in cols)
    insert_sql = f"INSERT INTO dbo.stg_DataCoSupplyChain ({col_list}) VALUES ({placeholders})"

    rows = list(df.itertuples(index=False, name=None))
    with get_connection("SmartSupplyChainDB") as conn:
        cur = conn.cursor()
        cur.fast_executemany = True
        cur.execute("TRUNCATE TABLE dbo.stg_DataCoSupplyChain;")
        for i in range(0, len(rows), batch_size):
            cur.executemany(insert_sql, rows[i : i + batch_size])
        conn.commit()
    return len(rows)


if __name__ == "__main__":
    loaded = load_staging()
    print(f"Loaded {loaded:,} rows into dbo.stg_DataCoSupplyChain")
