import logging
import os
import sys

format="[%(asctime)s: %(levelname)s: %(module)s: %(message)s]"
log_dir='logs'
log_filepath=os.path.join(log_dir,'continuos_log.log')
os.makedirs(log_dir,exist_ok=True)

logging.basicConfig(level=logging.INFO,format=format,
                    handlers=[
                        logging.FileHandler(log_filepath),
                        logging.StreamHandler(sys.stdout)
                    ]
                    )
logger=logging.getLogger("getting logger")