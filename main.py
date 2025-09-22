from src.TextSummerizer.logging import logger
from src.TextSummerizer.pipeline.data_ingestion_pipeline import DataIngestionTrainingPipeline

STAGE_NAME="Data Ingestion Stage"

try:
    logger.info(f">>>>>>>>>{STAGE_NAME} Initited")
    data_ingestion_pipeline=DataIngestionTrainingPipeline()
    data_ingestion_pipeline.initiate_data_ingestion_pipeline()
    logger.info(f"{STAGE_NAME} Complete")
except Exception as e:
    logger.exception(e)
    raise e
    