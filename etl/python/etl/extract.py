from pathlib import Path
from typing import Dict

from ..db.postgres import execute_sql_file


def run_staging_ddl(db_config: Dict, project_root: Path) -> None:
    """
    Create (or recreate) staging tables.
    """
    staging_dir = project_root / "sql" / "staging"
    create_file = staging_dir / "create_staging_tables.sql"
    execute_sql_file(db_config, create_file)


def drop_staging_tables(db_config: Dict, project_root: Path) -> None:
    staging_dir = project_root / "sql" / "staging"
    drop_file = staging_dir / "drop_staging_tables.sql"
    execute_sql_file(db_config, drop_file)
