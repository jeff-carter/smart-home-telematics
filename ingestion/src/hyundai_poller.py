import json
import os
from base_poller import BasePoller
from hyundai_kia_connect_api.VehicleManager import VehicleManager 
from pathlib import Path

class HyundaiPoller(BasePoller):
    def __init__(self):
        super().__init__()
        self.region = int(os.getenv("HYUNDAI_REGION"))
        self.brand = int(os.getenv("HYUNDAI_BRAND"))
        self.username = os.getenv("HYUNDAI_USERNAME")
        self.password = os.getenv("HYUNDAI_PASSWORD")
        self.pin = os.getenv("HYUNDAI_PIN")

    def fetch_and_store(self):
        
        self.fetch_data()
        
        # self.connect_db()

    def fetch_data(self):
        print(f"Authenticating with Bluelink for {self.username}...")
        vm = VehicleManager(
            region=self.region,
            brand=self.brand,
            username=self.username,
            password=self.password,
            pin=self.pin)
        vm.check_and_refresh_token()

        print("Scraping EV battery SoC and ICE odometer logs...")
        vm.update_all_vehicles_with_cached_state()

        if os.getenv("ENABLE_DUMPS", "false").lower() == "true":
            print("Dumping vehicle data to JSON files...")
            HyundaiPoller.dump_vehicles_to_json(vm.vehicles)

    @staticmethod
    def dump_vehicles_to_json(vehicles):
        directory = Path(__file__).resolve().parent.parent / "dumps"
        directory.mkdir(parents=True, exist_ok=True)
        for vehicle_id in vehicles:
            print(f"Dumping vehicle data for VIN {vehicles[vehicle_id].VIN}")
            file_path = directory / f"vehicle_{vehicles[vehicle_id].VIN}.json"
            with open(file_path, "w") as f:
                json.dump(vehicles[vehicle_id].__dict__, f, indent=4, default=str)
                print(f"Dumped vehicle data to {file_path}")
