from contextlib import contextmanager
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Tuple

import psycopg2
import psycopg2.extras


def _connection_params(db_config: Dict[str, Any]) -> Dict[str, Any]:
    return {
        "host": db_config["host"],
        "port": db_config["port"],
        "dbname": db_config["name"],
        "user": db_config["username"],
        "password": db_config["password"],
    }


@contextmanager
def get_connection(db_config: Dict[str, Any]):
    conn = psycopg2.connect(**_connection_params(db_config))
    try:
        yield conn
    finally:
        conn.close()


def execute_sql(
    db_config: Dict[str, Any],
    sql: str,
    params: Optional[Iterable[Any]] = None,
    commit: bool = True,
) -> None:
    with get_connection(db_config) as conn:
        with conn.cursor() as cur:
            cur.execute(sql, params)
        if commit:
            conn.commit()


def execute_sql_file(
    db_config: Dict[str, Any],
    sql_file_path: Path,
    commit: bool = True,
) -> None:
    sql = sql_file_path.read_text(encoding="utf-8")
    execute_sql(db_config, sql, commit=commit)


def fetch_all(
    db_config: Dict[str, Any],
    sql: str,
    params: Optional[Iterable[Any]] = None,
) -> List[Dict[str, Any]]:
    with get_connection(db_config) as conn:
        with conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor) as cur:
            cur.execute(sql, params)
            rows = cur.fetchall()
    return list(rows)
