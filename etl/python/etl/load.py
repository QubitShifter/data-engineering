from pathlib import Path
from typing import Dict

from ..db.postgres import execute_sql_file


def create_views(db_config: Dict, project_root: Path) -> None:
    """
    Create reporting / analytics views, e.g. vw_orders_summary.
    """
    view_dir = project_root / "sql" / "view"
    sql_file = view_dir / "vw_orders_summary.sql"
    execute_sql_file(db_config, sql_file)
