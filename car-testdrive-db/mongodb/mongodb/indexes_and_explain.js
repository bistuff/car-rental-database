db.vehicles_data.createIndex({ category: 1, "technical_specs.fuel_type": 1 })
db.vehicles_data.createIndex({ equipment: 1 })
db.search_logs.createIndex({ user_id: 1 })
