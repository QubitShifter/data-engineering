from pathlib import Path
from typing import Dict

from python.etl.extract import run_staging_ddl
from python.etl.load import create_views


def run_test_pipeline(db_config: Dict, project_root: Path) -> None:
    """
    Minimal test pipeline to validate connectivity and schema.
    """
    run_staging_ddl(db_config, project_root)
    create_views(db_config, project_root)
