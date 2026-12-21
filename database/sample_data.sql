-- ==========================================
-- PETCARE DATABASE MANAGEMENT SYSTEM
-- TABLE: pets
-- PURPOSE: Insert sample pet records
-- ==========================================

-- Select the PetCare database
USE petcare_db;

-- Insert 15 pets belonging to existing owners

INSERT INTO pets
(owner_id, pet_name, animal_type, breed, age, gender, weight)
VALUES
(1, 'Bruno', 'Dog', 'Labrador', 3, 'Male', 25.50),
(1, 'Coco', 'Cat', 'Persian', 2, 'Female', 4.20),
(2, 'Max', 'Dog', 'German Shepherd', 5, 'Male', 32.00),
(2, 'Milo', 'Cat', 'Siamese', 1, 'Male', 3.80),
(3, 'Rocky', 'Dog', 'Golden Retriever', 4, 'Male', 28.50),
(4, 'Luna', 'Cat', 'Persian', 2, 'Female', 4.50),
(4, 'Bella', 'Dog', 'Pug', 3, 'Female', 8.00),
(5, 'Charlie', 'Dog', 'Beagle', 2, 'Male', 12.00),
(6, 'Kitty', 'Cat', 'Domestic Shorthair', 1, 'Female', 3.50),
(6, 'Daisy', 'Rabbit', 'Holland Lop', 2, 'Female', 2.10),
(7, 'Oscar', 'Dog', 'Pomeranian', 4, 'Male', 6.50),
(8, 'Simba', 'Cat', 'Bengal', 3, 'Male', 5.20),
(9, 'Buddy', 'Dog', 'Bulldog', 5, 'Male', 24.00),
(10, 'Lily', 'Cat', 'Persian', 2, 'Female', 4.00),
(10, 'Molly', 'Dog', 'Shih Tzu', 3, 'Female', 7.50);

-- Display all inserted pet records

SELECT * FROM pets;

-- Count the total number of pets

SELECT COUNT(*) AS total_pets
FROM pets;



-- Insert sample veterinary doctors

INSERT INTO doctors
(doctor_name, specialization, phone, email)
VALUES
('Dr. Rahul Mehta', 'General Veterinary', '9810000001', 'rahul.doctor@petcare.com'),
('Dr. Priya Shah', 'Animal Surgery', '9810000002', 'priya.doctor@petcare.com'),
('Dr. Amit Joshi', 'Dermatology', '9810000003', 'amit.doctor@petcare.com'),
('Dr. Sneha Kulkarni', 'Veterinary Dentistry', '9810000004', 'sneha.doctor@petcare.com'),
('Dr. Karan Patil', 'Animal Nutrition', '9810000005', 'karan.doctor@petcare.com'),
('Dr. Neha Deshmukh', 'Pet Vaccination', '9810000006', 'neha.doctor@petcare.com'),
('Dr. Rohan Verma', 'Orthopedics', '9810000007', 'rohan.doctor@petcare.com'),
('Dr. Isha Rao', 'General Veterinary', '9810000008', 'isha.doctor@petcare.com');

-- Display all doctors
SELECT * FROM doctors;

-- Count total doctors
SELECT COUNT(*) AS total_doctors
FROM doctors;


-- Insert veterinary clinic services

INSERT INTO services
(service_name, description, price)
VALUES
('General Checkup', 'Routine health examination', 500.00),
('Vaccination', 'Standard pet vaccination', 800.00),
('Dental Cleaning', 'Professional dental cleaning', 1200.00),
('Grooming', 'Bathing and grooming service', 700.00),
('Blood Test', 'Complete blood examination', 1000.00),
('X-Ray', 'Digital X-ray examination', 1500.00),
('Deworming', 'Internal parasite treatment', 400.00),
('Wound Dressing', 'Cleaning and dressing wounds', 600.00),
('Ultrasound', 'Ultrasound examination', 2000.00),
('Pet Microchipping', 'Pet identification microchip', 900.00),
('Nail Trimming', 'Pet nail trimming service', 250.00),
('Emergency Consultation', 'Emergency veterinary consultation', 1800.00);

-- Display all available services
SELECT * FROM services;

-- Calculate the total number of services
SELECT COUNT(*) AS total_services
FROM services;


-- Insert sample appointment records
-- Each appointment is linked to an existing pet and doctor

INSERT INTO appointments
(pet_id, doctor_id, appointment_date, reason, status)
VALUES
(1, 1, '2026-12-10 10:00:00', 'Regular health checkup', 'Completed'),
(2, 6, '2026-12-11 11:00:00', 'Annual vaccination', 'Completed'),
(3, 2, '2026-12-12 09:30:00', 'Skin allergy treatment', 'Completed'),
(4, 1, '2026-12-13 12:00:00', 'General health examination', 'Completed'),
(5, 7, '2026-12-14 10:30:00', 'Leg injury examination', 'Completed'),
(6, 6, '2026-12-15 14:00:00', 'Vaccination', 'Completed'),
(7, 4, '2026-12-16 11:30:00', 'Dental examination', 'Completed'),
(8, 3, '2026-12-17 09:00:00', 'Skin infection', 'Completed'),
(9, 5, '2026-12-18 10:00:00', 'Nutrition consultation', 'Scheduled'),
(10, 1, '2026-12-19 11:00:00', 'Routine checkup', 'Scheduled'),
(11, 2, '2026-12-20 12:30:00', 'Surgical consultation', 'Scheduled'),
(12, 6, '2026-12-21 09:30:00', 'Vaccination', 'Scheduled'),
(13, 7, '2026-12-22 10:30:00', 'Joint pain examination', 'Scheduled'),
(14, 4, '2026-12-23 14:00:00', 'Dental cleaning', 'Scheduled'),
(15, 8, '2026-12-24 11:00:00', 'General health checkup', 'Scheduled'),
(1, 3, '2026-12-05 10:00:00', 'Skin examination', 'Cancelled'),
(3, 1, '2026-12-06 12:00:00', 'Follow-up consultation', 'Cancelled'),
(5, 5, '2026-12-07 09:00:00', 'Diet consultation', 'Completed'),
(8, 8, '2026-12-08 13:00:00', 'General consultation', 'Completed'),
(10, 2, '2026-12-09 15:00:00', 'Medical examination', 'Completed');

-- Display all appointments
SELECT * FROM appointments;

-- Count total appointments
SELECT COUNT(*) AS total_appointments
FROM appointments;



-- Link appointments with their respective services

INSERT INTO appointment_services
(appointment_id, service_id, quantity, price_at_booking)
VALUES
(1, 1, 1, 500.00),
(1, 5, 1, 1000.00),
(2, 2, 1, 800.00),
(3, 1, 1, 500.00),
(3, 8, 1, 600.00),
(4, 1, 1, 500.00),
(5, 6, 1, 1500.00),
(6, 2, 1, 800.00),
(7, 3, 1, 1200.00),
(8, 5, 1, 1000.00),
(9, 11, 1, 250.00),
(9, 1, 1, 500.00),
(10, 1, 1, 500.00),
(11, 12, 1, 1800.00),
(12, 2, 1, 800.00),
(13, 6, 1, 1500.00),
(14, 3, 1, 1200.00),
(15, 1, 1, 500.00),
(18, 11, 1, 250.00),
(19, 1, 1, 500.00),
(20, 5, 1, 1000.00);

-- Display appointment-service relationships
SELECT * FROM appointment_services;

-- Count total service entries
SELECT COUNT(*) AS total_service_entries
FROM appointment_services;




-- Insert treatment records for completed appointments

INSERT INTO treatments
(appointment_id, diagnosis, treatment_notes, treatment_cost, treatment_date)
VALUES
(1, 'Routine Checkup', 'Pet is healthy. No major concerns.', 500.00, '2026-12-10'),
(2, 'Vaccination', 'Annual vaccination administered successfully.', 800.00, '2026-12-11'),
(3, 'Skin Allergy', 'Prescribed medication for skin irritation.', 1100.00, '2026-12-12'),
(4, 'General Examination', 'Healthy condition confirmed.', 500.00, '2026-12-13'),
(5, 'Leg Injury', 'Minor injury treated and medication prescribed.', 1800.00, '2026-12-14'),
(6, 'Vaccination', 'Vaccination completed successfully.', 800.00, '2026-12-15'),
(7, 'Dental Problem', 'Dental cleaning completed.', 1200.00, '2026-12-16'),
(8, 'Skin Infection', 'Treatment provided for skin infection.', 1300.00, '2026-12-17'),
(18, 'Diet Consultation', 'Diet plan recommended.', 750.00, '2026-12-07'),
(19, 'General Consultation', 'General health assessment completed.', 500.00, '2026-12-08'),
(20, 'Medical Examination', 'Medical examination completed.', 1000.00, '2026-12-09');

-- View all treatment records
SELECT * FROM treatments;

-- Calculate total treatment records
SELECT COUNT(*) AS total_treatments
FROM treatments;



-- Insert pet vaccination history and upcoming schedules

INSERT INTO vaccinations
(pet_id, vaccine_name, vaccination_date, next_due_date)
VALUES
(1, 'Rabies Vaccine', '2026-01-10', '2027-01-10'),
(2, 'Feline Tricat Vaccine', '2026-03-15', '2027-03-15'),
(3, 'DHPP Vaccine', '2026-02-20', '2027-02-20'),
(4, 'Rabies Vaccine', '2026-04-12', '2027-04-12'),
(5, 'Rabies Vaccine', '2026-05-18', '2027-05-18'),
(6, 'Feline Tricat Vaccine', '2026-06-10', '2027-06-10'),
(7, 'DHPP Vaccine', '2026-07-05', '2027-07-05'),
(8, 'Rabies Vaccine', '2026-08-14', '2027-08-14'),
(9, 'Rabies Vaccine', '2026-09-01', '2027-09-01'),
(10, 'Rabbit Hemorrhagic Disease Vaccine', '2026-10-10', '2027-01-10'),
(11, 'DHPP Vaccine', '2026-11-05', '2027-11-05'),
(12, 'Rabies Vaccine', '2026-11-20', '2027-11-20'),
(13, 'Rabies Vaccine', '2026-12-01', '2027-12-01'),
(14, 'Feline Tricat Vaccine', '2026-12-05', '2027-12-05'),
(15, 'DHPP Vaccine', '2026-12-10', '2027-12-10');

-- Display vaccination records
SELECT * FROM vaccinations;

-- Count total vaccination records
SELECT COUNT(*) AS total_vaccinations
FROM vaccinations;



-- Insert payment records for completed treatments

INSERT INTO payments
(treatment_id, amount, payment_date, payment_method, payment_status)
VALUES
(1, 500.00, '2026-12-10', 'UPI', 'Paid'),
(2, 800.00, '2026-12-11', 'Cash', 'Paid'),
(3, 1100.00, '2026-12-12', 'Card', 'Paid'),
(4, 500.00, '2026-12-13', 'UPI', 'Paid'),
(5, 1800.00, '2026-12-14', 'Cash', 'Paid'),
(6, 800.00, '2026-12-15', 'UPI', 'Paid'),
(7, 1200.00, '2026-12-16', 'Card', 'Paid'),
(8, 1300.00, '2026-12-17', 'UPI', 'Paid'),
(9, 750.00, '2026-12-07', 'Cash', 'Paid'),
(10, 500.00, NULL, NULL, 'Pending'),
(11, 1000.00, NULL, NULL, 'Pending');

-- Display all payment records
SELECT * FROM payments;

-- Count total payments
SELECT COUNT(*) AS total_payments
FROM payments;

-- Calculate total revenue from paid payments
SELECT SUM(amount) AS total_revenue
FROM payments
WHERE payment_status = 'Paid';

