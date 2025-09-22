import os
from box.exceptions import BoxValueError
import yaml
from src.TextSummerizer.logging import logger
from ensure import ensure_annotations
from box import ConfigBox
from pathlib import Path
from typing import List

@ensure_annotations
def read_yaml(filepath: Path)->ConfigBox:
    """read yaml file and returns
    Args: 
        filepath (str): Path like input
    Raises:
        ValueError: if yaml file is empty
        e: empty file
    Returns:
        ConfigBox: ConfigBox type
    """
    try:
        with open(filepath,'r') as yaml_file:
            content=yaml.safe_load(yaml_file)
            logger.info(f'yaml file: {filepath} loaded succefully')
            return ConfigBox(content)
    except BoxValueError as e:
        raise ValueError("yaml file is empty")
    except Exception as e:
        raise e
    
def create_directories(path_to_directories: List[Path],verbose:bool=True)->None:
    '''Create directory at given directory path
    Args:
        path_to_directories: list of path like strings
        ignore_bool(bool,optional): ignore if multiple dirs is to be created default is True
    '''
    for path in path_to_directories:
        os.makedirs(path,exist_ok=True)
        if verbose:
            logger.info(f'created directory at {path}')
    




