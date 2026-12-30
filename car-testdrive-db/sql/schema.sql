DROP DATABASE IF EXISTS car_rental_db;
CREATE DATABASE car_rental_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE car_rental_db;

-- 1. Πίνακας Καταστημάτων / Τοποθεσιών
CREATE TABLE LOCATIONS (
    location_id INT PRIMARY KEY,
    city VARCHAR(50) NOT NULL,
    address VARCHAR(150) NOT NULL,
    phone VARCHAR(20) NOT NULL
) ENGINE=InnoDB;

-- 2. Πίνακας Χρηστών
CREATE TABLE USERS (
    user_id INT PRIMARY KEY,
    full_name VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL UNIQUE,
    phone VARCHAR(20) NOT NULL,
    driver_license_no VARCHAR(30) NOT NULL UNIQUE
) ENGINE=InnoDB;

-- 3. Πίνακας Οχημάτων (συνδέεται με MongoDB μέσω vehicle_id <-> _id)
CREATE TABLE VEHICLES (
    vehicle_id INT PRIMARY KEY,
    location_id INT NOT NULL,
    price DECIMAL(10, 2) NOT NULL CHECK (price > 0),
    availability_status ENUM('available', 'reserved', 'sold', 'unavailable') NOT NULL DEFAULT 'available',
    year INT NOT NULL CHECK (year > 1980),
    km_of_drive INT NOT NULL CHECK (km_of_drive >= 0),
    CONSTRAINT fk_vehicles_location FOREIGN KEY (location_id) REFERENCES LOCATIONS(location_id)
) ENGINE=InnoDB;

-- 4. Πίνακας Κρατήσεων & Test Drives (50.000 εγγραφές)
CREATE TABLE BOOKINGS (
    booking_id INT PRIMARY KEY,
    user_id INT NOT NULL,
    vehicle_id INT NOT NULL,
    booking_type ENUM('rental', 'test_drive') NOT NULL,
    start_date DATETIME NOT NULL,
    end_date DATETIME NOT NULL,
    total_cost DECIMAL(10, 2) NOT NULL CHECK (total_cost >= 0),
    booking_status ENUM('pending', 'confirmed', 'completed', 'cancelled') NOT NULL DEFAULT 'pending',
    CONSTRAINT chk_booking_dates CHECK (end_date > start_date),
    CONSTRAINT fk_bookings_user FOREIGN KEY (user_id) REFERENCES USERS(user_id),
    CONSTRAINT fk_bookings_vehicle FOREIGN KEY (vehicle_id) REFERENCES VEHICLES(vehicle_id)
) ENGINE=InnoDB;

-- 5. Πίνακας Πληρωμών
CREATE TABLE PAYMENTS (
    payment_id INT PRIMARY KEY,
    booking_id INT NOT NULL UNIQUE,
    amount DECIMAL(10, 2) NOT NULL CHECK (amount >= 0),
    payment_method ENUM('card', 'cash', 'bank_transfer') NOT NULL,
    payment_status ENUM('pending', 'paid', 'failed', 'refunded') NOT NULL DEFAULT 'pending',
    CONSTRAINT fk_payments_booking FOREIGN KEY (booking_id) REFERENCES BOOKINGS(booking_id)
) ENGINE=InnoDB;

-- 6. Πίνακας Συντήρησης Οχημάτων
CREATE TABLE MAINTENANCE (
    maintenance_id INT PRIMARY KEY,
    vehicle_id INT NOT NULL,
    service_date DATE NOT NULL,
    description VARCHAR(255) NOT NULL,
    cost DECIMAL(10, 2) NOT NULL CHECK (cost >= 0),
    CONSTRAINT fk_maintenance_vehicle FOREIGN KEY (vehicle_id) REFERENCES VEHICLES(vehicle_id)
) ENGINE=InnoDB;

