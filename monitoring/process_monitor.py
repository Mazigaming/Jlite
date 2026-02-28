import psutil
import json
import os
from datetime import datetime

MEMORY_PATH = os.path.join(os.path.dirname(__file__), "..", "memory", "memory.json")

def scan_processes():
    suspicious = []

    for proc in psutil.process_iter(['pid','name','cpu_percent']):
        try:
            if proc.info['cpu_percent'] > 60:
                suspicious.append(proc.info)
        except:
            continue

    if suspicious:
        with open(MEMORY_PATH,"r") as f:
            mem = json.load(f)

        mem["monitoring_state"]["process_anomalies"].append({
            "time": str(datetime.now()),
            "details": suspicious
        })

        with open(MEMORY_PATH,"w") as f:
            json.dump(mem,f,indent=4)

    return suspicious
