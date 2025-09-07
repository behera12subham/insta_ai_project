
import json, os

def safe_read_json(path):
    try:
        with open(path) as f:
            return json.load(f)
    except Exception as e:
        return {"error": str(e)}

def safe_write_json(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    try:
        with open(path,"w") as f:
            json.dump(data,f,indent=2)
    except Exception as e:
        print("write error", e)
