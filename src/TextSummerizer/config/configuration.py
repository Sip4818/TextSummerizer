from src.TextSummerizer.constants import CONFIG_FILE_PATH,PARAMS_FILE_PATH
from src.TextSummerizer.utils.common import read_yaml,create_directories
from src.TextSummerizer.entity import DataIngestionConfig



class ConfigurationManager:
    def __init__(self,
                 config_filepath=CONFIG_FILE_PATH,
                 params_filepath=PARAMS_FILE_PATH)->DataIngestionConfig:
        self.config=read_yaml(config_filepath)
        self.params=read_yaml(params_filepath)
        create_directories([self.config.root])

    def get_data_ingestion_config(self):
        config=self.config.data_ingestion
        create_directories([config.root_dir])

        data_ingestion_config=DataIngestionConfig(
            root_dir = config.root_dir,
            source_URL = config.source_URL,
            local_data_file= config.local_data_file,
            unzip_dir= config.unzip_dir

        )
        return data_ingestion_config
