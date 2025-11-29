from pathlib import Path
from typing import Dict

from python.etl.extract import run_staging_ddl
from python.etl.transform import transform_orders, transform_customers
from python.etl.load import create_views


def run_daily_orders_pipeline(db_config: Dict, project_root: Path) -> None:
    """
    High-level orchestration for the daily orders pipeline.
    """
    run_staging_ddl(db_config, project_root)
    # TODO: load raw data into staging.orders_raw and staging.customer_raw
    transform_customers(db_config, project_root)
    transform_orders(db_config, project_root)
    create_views(db_config, project_root)
