from transformers import AutoModel, AutoTokenizer
import json
with open("config/mocap.json", "r", encoding="utf-8") as f: #read the mocap config
    config = json.load(f)
    #note: future me create the folder if it dont exist first :3
model = AutoModel.from_pretrained(
    config["model"],
    cache_dir="./models",
    local_files_only=config["offline_mode"]
)