from pathlib import Path
from typing import Dict

from .postgres import execute_sql_file


def run_sql_folder(db_config: Dict, folder: Path) -> None:
    """
    Execute all .sql files in a folder in alphabetical order.
    """
    for sql_file in sorted(folder.glob("*.sql")):
        execute_sql_file(db_config, sql_file)
