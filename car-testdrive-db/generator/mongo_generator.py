import json
import random
from datetime import datetime, timedelta

NUM_VEHICLES = 10000
NUM_USERS = 5000
NUM_SEARCH_LOGS = 5000

brands_models = {
    "Toyota": ["Yaris Hybrid", "Corolla", "C-HR", "RAV4"],
    "Peugeot": ["208", "2008 GT", "308", "3008"],
    "Volkswagen": ["Polo", "Golf", "T-Roc", "Tiguan"],
    "Hyundai": ["i20", "i30", "Tucson", "Kona"],
    "BMW": ["118i", "320d", "X1", "X3"],
    "Mercedes": ["A180", "C200", "GLA 200", "GLC"]
}

categories = ["Hatchback", "SUV", "Sedan", "Crossover"]
transmissions = ["Automatic", "Manual"]
fuel_types = ["Petrol", "Diesel", "Hybrid", "Electric"]

all_equipment = [
    "Rear View Camera", "Adaptive Cruise Control", "Apple CarPlay",
    "Android Auto", "Lane Assist", "LED Headlights", "Parking Sensors",
    "Sport Mode", "Heated Seats", "Navigation System", "Sunroof"
]

sample_comments = [
    "Πολύ οικονομικό και άνετο στην πόλη.",
    "Εξαιρετικό κράτημα στον δρόμο και ωραίο εσωτερικό.",
    "Πολύ καλό στο test drive, αθόρυβος κινητήρας.",
    "Άνετο για ταξίδια, αλλά λίγο μικρό πορτμπαγκάζ.",
    "Άψογη κατάσταση και πολύ καλή εξυπηρέτηση."
]

usernames = ["maria_k", "nikos_p", "giorgos_d", "eleni_99", "kostas_m", "anna_s", "dimitris_t"]

# 1. Δημιουργία 10.000 εγγράφων για τη συλλογή vehicles_data
vehicles_data = []
for v_id in range(1, NUM_VEHICLES + 1):
    brand = random.choice(list(brands_models.keys()))
    model = random.choice(brands_models[brand])
    
    reviews = []
    for _ in range(random.randint(0, 4)):
        random_days = random.randint(1, 365)
        review_date = (datetime.now() - timedelta(days=random_days)).strftime("%Y-%m-%d")
        reviews.append({
            "user_id": random.randint(1, NUM_USERS),
            "username": random.choice(usernames),
            "rating": random.randint(3, 5),
            "comment": random.choice(sample_comments),
            "date": review_date
        })
        
    vehicle_doc = {
        "vehicle_id": v_id,
        "brand": brand,
        "model": model,
        "category": random.choice(categories),
        "technical_specs": {
            "engine_cc": random.choice([999, 1199, 1490, 1598, 1995]),
            "horsepower": random.randint(90, 220),
            "transmission": random.choice(transmissions),
            "fuel_type": random.choice(fuel_types)
        },
        "equipment": random.sample(all_equipment, k=random.randint(3, 6)),
        "reviews": reviews
    }
    vehicles_data.append(vehicle_doc)

# 2. Δημιουργία 5.000 εγγράφων για τη συλλογή search_logs
search_logs = []
for _ in range(NUM_SEARCH_LOGS):
    random_days = random.randint(1, 90)
    log_time = (datetime.now() - timedelta(days=random_days)).strftime("%Y-%m-%dT%H:%M:%SZ")
    
    filters = {}
    if random.choice([True, False]):
        filters["category"] = random.choice(categories)
    if random.choice([True, False]):
        filters["max_price"] = random.choice([40, 50, 60, 80, 100])
    if random.choice([True, False]):
        filters["transmission"] = random.choice(transmissions)
    if not filters:
        filters["fuel_type"] = random.choice(fuel_types)
        
    log_doc = {
        "user_id": random.randint(1, NUM_USERS),
        "timestamp": log_time,
        "filters_applied": filters,
        "results_count": random.randint(1, 50),
        "clicked_vehicle_ids": random.sample(range(1, NUM_VEHICLES + 1), k=random.randint(1, 3))
    }
    search_logs.append(log_doc)

with open("generated_vehicles_data.json", "w", encoding="utf-8") as f:
    json.dump(vehicles_data, f, ensure_ascii=False, indent=2)

with open("generated_search_logs.json", "w", encoding="utf-8") as f:
    json.dump(search_logs, f, ensure_ascii=False, indent=2)

print("Ολοκληρώθηκε! Δημιουργήθηκαν 10.000 οχήματα και 5.000 search logs.")
