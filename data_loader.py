"""Validated CSV/JSON dataset loader."""
import csv, json
from pathlib import Path


def load_dataset(folder):
    folder = Path(folder)
    with (folder / "parcels.csv").open(newline="", encoding="utf-8") as f:
        parcels = [{**row, "weight": int(row["weight"]), "priority": int(row["priority"]),
                    "deadline": int(row["deadline"]), "value": int(row["value"])}
                   for row in csv.DictReader(f)]
    with (folder / "roads.csv").open(newline="", encoding="utf-8") as f:
        roads = [{**row, "distance": float(row["distance"])} for row in csv.DictReader(f)]
    with (folder / "vehicle.json").open(encoding="utf-8") as f:
        vehicle = json.load(f)
    if len({p["parcel_id"] for p in parcels}) != len(parcels):
        raise ValueError("Parcel IDs must be unique")
    known = {r[k] for r in roads for k in ("location_a", "location_b")}
    if vehicle["depot"] not in known:
        raise ValueError("Depot is not present in road network")
    missing = sorted({p["destination"] for p in parcels} - known)
    if missing:
        raise ValueError(f"Parcel destinations missing from road network: {missing}")
    if int(vehicle["capacity"]) < 0:
        raise ValueError("Vehicle capacity cannot be negative")
    return parcels, roads, {"capacity": int(vehicle["capacity"]), "depot": vehicle["depot"]}
