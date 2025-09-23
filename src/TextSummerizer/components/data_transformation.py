from transformers import AutoTokenizer
from datasets import load_from_disk
from src.TextSummerizer.entity import DataTransformationConfig
from src.TextSummerizer.logging import logger
import os


class DataTransformation:
    def __init__(self,data_transformation_config:DataTransformationConfig):
        self.config=data_transformation_config
        self.tokenizer= AutoTokenizer.from_pretrained(self.config.tokenizer_name)  #load a tokenizer


    def convert_examples_to_features(self,example_batch):
        input_encodings = self.tokenizer(example_batch['dialogue'] , max_length = 1024, truncation = True )
        with self.tokenizer.as_target_tokenizer():
            target_encodings = self.tokenizer(example_batch['summary'], max_length = 128, truncation = True )

        return {
            'input_ids' : input_encodings['input_ids'],
            'attention_mask': input_encodings['attention_mask'],
            'labels': target_encodings['input_ids']
        }
    def convert(self):
        data_samsum=load_from_disk(self.config.data_path)
        data_sumsum_pt=data_samsum.map(self.convert_examples_to_features, batched=True)
        data_sumsum_pt.save_to_disk(os.path.join(self.config.root_dir,"samsum_dataset"))