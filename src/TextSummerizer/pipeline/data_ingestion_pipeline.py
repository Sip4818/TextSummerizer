from src.TextSummerizer.config.configuration import ConfigurationManager
from src.TextSummerizer.components.data_ingestion import DataIngestion


class DataIngestionTrainingPipeline:
    def __init__(self):
        pass
    def initiate_data_ingestion_pipeline(self):
        config=ConfigurationManager()
        data_ingestion_config=config.get_data_ingestion_config()
        data_ingestion=DataIngestion(data_ingestion_config)
        data_ingestion.initiate_data_ingestion()