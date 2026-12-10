from datasets import load_dataset

def load_data(split: str):
    dataset = load_dataset(
        "wikimedia/wikipedia",
        "20231101.en",
        split=split,
        data_dir="C:/Users/alexm/Projects/llm/data/raw"
    )
    return dataset