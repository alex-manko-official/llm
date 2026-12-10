import torch
import pandas as pd
from llm.data_loader import load_data

data = load_data("train")
# pd.read_parquet("data/raw/train.parquet")