import argparse
from pathlib import Path

from src.config_loader import load_config
from utils.logging_utils import setup_logging, get_logger
from etl.extract import run_staging_ddl
from etl.transform import transform_orders, transform_customers
from etl.load import create_views


def main() -> None:
    parser = argparse.ArgumentParser(description="Run ETL pipelines.")
    parser.add_argument(
        "--env",
        default=None,
        help="Environment to use (dev, prod). Defaults to environment from .env.",
    )
    parser.add_argument(
        "--pipeline",
        default="daily_orders",
        help="Pipeline name (daily_orders, test, etc.)",
    )
    args = parser.parse_args()

    # Setup logging first
    setup_logging()
    logger = get_logger("etl")

    # Load configuration
    config = load_config(args.env)
    db_config = config["database"]
    project_root = Path(__file__).resolve().parents[1]

    logger.info("Starting pipeline: %s", args.pipeline)
    logger.info("Environment: %s", config.get("env"))

    if args.pipeline == "daily_orders":
        run_staging_ddl(db_config, project_root)
        # Here you’d normally load raw data into staging.* tables
        transform_customers(db_config, project_root)
        transform_orders(db_config, project_root)
        create_views(db_config, project_root)
    elif args.pipeline == "test":
        # You can define a simpler test path
        run_staging_ddl(db_config, project_root)
        create_views(db_config, project_root)
    else:
        logger.error("Unknown pipeline: %s", args.pipeline)
        raise SystemExit(1)

    logger.info("Pipeline %s finished successfully", args.pipeline)


if __name__ == "__main__":
    main()
