import os
from urllib import request
import zipfile
from src.TextSummerizer.logging import logger
from src.TextSummerizer.entity import DataIngestionConfig





class DataIngestion:
    def __init__(self,data_ingestion_config:DataIngestionConfig):
        self.config=data_ingestion_config

    def download_file(self):
        if not os.path.exists(self.config.local_data_file):
            filename, headers = request.urlretrieve(
                url = self.config.source_URL,
                filename = self.config.local_data_file
            )
            logger.info(f"File is downloaded")
        else:
            logger.info(f"File already exits")        

    def extract_zip_file(self):
        unzip_path = self.config.unzip_dir
        os.makedirs(unzip_path, exist_ok=True)
        with zipfile.ZipFile(self.config.local_data_file, 'r') as zip_ref:
            zip_ref.extractall(unzip_path)        
        logger.info('unzipped the file')

    def initiate_data_ingestion(self):
        try:
            self.download_file()
            self.extract_zip_file()
        except Exception as e:
            raise e



