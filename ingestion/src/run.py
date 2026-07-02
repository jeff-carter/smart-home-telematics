import os
from pathlib import Path
from dotenv import load_dotenv
from hyundai_poller import HyundaiPoller

env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(dotenv_path=env_path)

if __name__ == "__main__":
    print("--- Ingestion Task Triggered ---")
    
    hyundai_poller = HyundaiPoller()
    
    try:
        hyundai_poller.fetch_and_store()
        print("--- Ingestion Completed Successfully ---")
    except Exception as e:
        print(f"Ingestion crashed: {e}")
