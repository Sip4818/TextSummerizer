from src.TextSummerizer.logging import logger
from src.TextSummerizer.pipeline.data_ingestion_pipeline import DataIngestionTrainingPipeline
from src.TextSummerizer.pipeline.data_transformation_pipeline import DataTransformationPipeline
from src.TextSummerizer.pipeline.model_trainer_pipeline import ModelTrainerPipeline

STAGE_NAME="Data Ingestion Stage"

try:
    logger.info(f">>>>>>>>>{STAGE_NAME} Initited")
    data_ingestion_pipeline=DataIngestionTrainingPipeline()
    data_ingestion_pipeline.initiate_data_ingestion_pipeline()
    logger.info(f"{STAGE_NAME} Complete")
except Exception as e:
    logger.exception(e)
    raise e
    
STAGE_NAME="Data Transformation Stage"
try:
    logger.info(f">>>>>>>>>{STAGE_NAME} Initited")
    data_transformation_pipeline=DataTransformationPipeline()
    data_transformation_pipeline.initiate_data_transformation()
    logger.info(f"{STAGE_NAME} Complete")
except Exception as e:
    logger.exception(e)
    raise e

STAGE_NAME="Model Training Stage"
try:
    logger.info(f">>>>>>>>>{STAGE_NAME} Initited")
    data_transformation_pipeline=ModelTrainerPipeline()
    data_transformation_pipeline.initiate_model_trainer()
    logger.info(f"{STAGE_NAME} Complete")
except Exception as e:
    logger.exception(e)
    raise e

