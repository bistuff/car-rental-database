import json
import random
from datetime import datetime, timedelta

NUM_LOCATIONS = 10
NUM_USERS = 5000
NUM_VEHICLES = 10000
NUM_BOOKINGS = 50000
NUM_MAINTENANCE = 15000
NUM_SEARCH_LOGS = 5000

cities = [
    ("Αθήνα", "Λεωφ. Συγγρού 120", "2109210001"),
    ("Θεσσαλονίκη", "Τσιμισκή 45", "2310220002"),
    ("Πάτρα", "Αγίου Νικολάου 18", "2610330003"),
    ("Ηράκλειο", "Λεωφ. Δημοκρατίας 50", "2810440004"),
    ("Λάρισα", "Κύπρου 72", "2410550005"),
    ("Βόλος", "Δημητριάδος 110", "2421060006"),
    ("Ιωάννινα", "Δωδώνης 34", "2651070007"),
    ("Κοζάνη", "Παύλου Μελά 15", "2461080008"),
    ("Καβάλα", "Ομονοίας 88", "2510990009"),
    ("Χανιά", "Χατζημιχάλη Γιάνναρη 22", "2821010010")
]

first_names = ["Γιώργος", "Μαρία", "Νίκος", "Ελένη", "Κώστας", "Άννα", "Δημήτρης", "Κατερίνα", "Γιάννης", "Σοφία"]
last_names = ["Παπαδόπουλος", "Καραγιάννη", "Νικολάου", "Οικονόμου", "Μαυρίδης", "Αθανασίου", "Βασιλείου", "Δήμου"]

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
maint_descriptions = ["Αλλαγή λαδιών & φίλτρων", "Έλεγχος φρένων", "Αλλαγή ελαστικών", "Γενικό Service", "Έλεγχος ΚΤΕΟ"]

print("1/3 Δημιουργία SQL δεδομένων για MySQL...")
with open("generated_mysql_data.sql", "w", encoding="utf-8") as sql_file:
    sql_file.write("USE car_rental_db;\nSET FOREIGN_KEY_CHECKS=0;\n\n")

    # 1. LOCATIONS
    vals = []
    for i, (city, addr, phone) in enumerate(cities, start=1):
        vals.append(f"({i}, '{city}', '{addr}', '{phone}')")
    sql_file.write("INSERT INTO LOCATIONS VALUES\n" + ",\n".join(vals) + ";\n\n")

    # 2. USERS (5.000)
    vals = []
    for u_id in range(1, NUM_USERS + 1):
        fname = f"{random.choice(first_names)} {random.choice(last_names)}"
        email = f"user{u_id}@example.com"
        phone = f"69{random.randint(10000000, 99999999)}"
        lic = f"GR{100000 + u_id}"
        vals.append(f"({u_id}, '{fname}', '{email}', '{phone}', '{lic}')")
        if len(vals) == 1000:
            sql_file.write("INSERT INTO USERS VALUES\n" + ",\n".join(vals) + ";\n")
            vals = []
    if vals:
        sql_file.write("INSERT INTO USERS VALUES\n" + ",\n".join(vals) + ";\n")
    sql_file.write("\n")

    # 3. VEHICLES (10.000)
    vehicle_prices = {}
    vals = []
    for v_id in range(1, NUM_VEHICLES + 1):
        loc_id = random.randint(1, NUM_LOCATIONS)
        price = round(random.uniform(30.0, 150.0), 2)
        vehicle_prices[v_id] = price
        status = random.choices(['available', 'reserved', 'sold', 'unavailable'], weights=[70, 20, 5, 5])[0]
        year = random.randint(2015, 2026)
        km = random.randint(500, 180000)
        vals.append(f"({v_id}, {loc_id}, {price}, '{status}', {year}, {km})")
        if len(vals) == 1000:
            sql_file.write("INSERT INTO VEHICLES VALUES\n" + ",\n".join(vals) + ";\n")
            vals = []
    if vals:
        sql_file.write("INSERT INTO VEHICLES VALUES\n" + ",\n".join(vals) + ";\n")
    sql_file.write("\n")

    # 4. BOOKINGS (50.000) & 5. PAYMENTS (50.000)
    b_vals, p_vals = [], []
    base_date = datetime(2025, 1, 1)
    for b_id in range(1, NUM_BOOKINGS + 1):
        u_id = random.randint(1, NUM_USERS)
        v_id = random.randint(1, NUM_VEHICLES)
        b_type = random.choices(['rental', 'test_drive'], weights=[75, 25])[0]
        start = base_date + timedelta(days=random.randint(0, 700), hours=random.randint(8, 18))
        days = random.randint(1, 7) if b_type == 'rental' else 1
        end = start + (timedelta(days=days) if b_type == 'rental' else timedelta(hours=1))
        cost = round(vehicle_prices[v_id] * days, 2) if b_type == 'rental' else 0.00
        b_status = random.choice(['pending', 'confirmed', 'completed', 'cancelled'])
        b_vals.append(f"({b_id}, {u_id}, {v_id}, '{b_type}', '{start:%Y-%m-%d %H:%M:%S}', '{end:%Y-%m-%d %H:%M:%S}', {cost}, '{b_status}')")

        p_method = random.choice(['card', 'cash', 'bank_transfer'])
        p_status = 'paid' if b_status in ('confirmed', 'completed') else 'pending'
        p_vals.append(f"({b_id}, {b_id}, {cost}, '{p_method}', '{p_status}')")

        if len(b_vals) == 1000:
            sql_file.write("INSERT INTO BOOKINGS VALUES\n" + ",\n".join(b_vals) + ";\n")
            sql_file.write("INSERT INTO PAYMENTS VALUES\n" + ",\n".join(p_vals) + ";\n")
            b_vals, p_vals = [], []
    if b_vals:
        sql_file.write("INSERT INTO BOOKINGS VALUES\n" + ",\n".join(b_vals) + ";\n")
        sql_file.write("INSERT INTO PAYMENTS VALUES\n" + ",\n".join(p_vals) + ";\n")
    sql_file.write("\n")

    # 6. MAINTENANCE (15.000)
    m_vals = []
    for m_id in range(1, NUM_MAINTENANCE + 1):
        v_id = random.randint(1, NUM_VEHICLES)
        s_date = (base_date + timedelta(days=random.randint(0, 700))).strftime("%Y-%m-%d")
        desc = random.choice(maint_descriptions)
        m_cost = round(random.uniform(50.0, 600.0), 2)
        m_vals.append(f"({m_id}, {v_id}, '{s_date}', '{desc}', {m_cost})")
        if len(m_vals) == 1000:
            sql_file.write("INSERT INTO MAINTENANCE VALUES\n" + ",\n".join(m_vals) + ";\n")
            m_vals = []
    if m_vals:
        sql_file.write("INSERT INTO MAINTENANCE VALUES\n" + ",\n".join(m_vals) + ";\n")

    sql_file.write("\nSET FOREIGN_KEY_CHECKS=1;\n")

print("2/3 Δημιουργία JSON δεδομένων για MongoDB...")
vehicles_data = []
for v_id in range(1, NUM_VEHICLES + 1):
    brand = random.choice(list(brands_models.keys()))
    model = random.choice(brands_models[brand])
    reviews = []
    for _ in range(random.randint(0, 4)):
        review_date = (datetime.now() - timedelta(days=random.randint(1, 365))).strftime("%Y-%m-%d")
        reviews.append({
            "user_id": random.randint(1, NUM_USERS),
            "username": f"user_{random.randint(1, NUM_USERS)}",
            "rating": random.randint(3, 5),
            "comment": random.choice(sample_comments),
            "date": review_date
        })
    vehicles_data.append({
        "_id": v_id,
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
    })

search_logs = []
for _ in range(NUM_SEARCH_LOGS):
    log_time = (datetime.now() - timedelta(days=random.randint(1, 90))).strftime("%Y-%m-%dT%H:%M:%SZ")
    filters = {}
    if random.choice([True, False]):
        filters["category"] = random.choice(categories)
    if random.choice([True, False]):
        filters["max_price"] = random.choice([40, 50, 60, 80, 100])
    if random.choice([True, False]):
        filters["transmission"] = random.choice(transmissions)
    if not filters:
        filters["fuel_type"] = random.choice(fuel_types)
    search_logs.append({
        "user_id": random.randint(1, NUM_USERS),
        "timestamp": log_time,
        "filters_applied": filters,
        "results_count": random.randint(1, 50),
        "clicked_vehicle_ids": random.sample(range(1, NUM_VEHICLES + 1), k=random.randint(1, 3))
    })

with open("generated_vehicles_data.json", "w", encoding="utf-8") as f:
    json.dump(vehicles_data, f, ensure_ascii=False, indent=2)

with open("generated_search_logs.json", "w", encoding="utf-8") as f:
    json.dump(search_logs, f, ensure_ascii=False, indent=2)

print("3/3 ΟΛΟΚΛΗΡΩΘΗΚΕ! Δημιουργήθηκαν: generated_mysql_data.sql, generated_vehicles_data.json, generated_search_logs.json")
