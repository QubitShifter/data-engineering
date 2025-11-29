from pathlib import Path
from typing import Dict

from ..db.postgres import execute_sql_file


def transform_orders(db_config: Dict, project_root: Path) -> None:
    sql_dir = project_root / "sql" / "transforms"
    sql_file = sql_dir / "_transform_orders.sql"
    execute_sql_file(db_config, sql_file)


def transform_customers(db_config: Dict, project_root: Path) -> None:
    sql_dir = project_root / "sql" / "transforms"
    sql_file = sql_dir / "_transform_customer.sql"
    execute_sql_file(db_config, sql_file)
