from transformers import AutoModel, AutoTokenizer
import json, os
if not os.path.exists("config/mocap.json"):
    os.makedirs("config", exist_ok=True)#create the directory
    #write a default mocap config
    def_config={
        "model": "some model",
        "offline_mode": False,
        "easter": "egg"
    }
    with open("config/mocap.json","w",encoding="utf-8") as f:
        json.dump(def_config, f)
        
with open("config/mocap.json", "r", encoding="utf-8") as f: #read the mocap config
    config = json.load(f)
model = AutoModel.from_pretrained(
    config["model"],
    cache_dir="./models",
    local_files_only=config["offline_mode"]
)