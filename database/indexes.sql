CREATE INDEX idx_pet_name
ON pets(pet_name);

CREATE INDEX idx_appointment_date
ON appointments(appointment_date);

CREATE INDEX idx_vaccine_due_date
ON vaccinations(next_due_date);


SHOW INDEX FROM pets;

SHOW INDEX FROM appointments;

SHOW INDEX FROM vaccinations;


EXPLAIN
SELECT *
FROM pets
WHERE pet_name = 'Bruno';


EXPLAIN
SELECT *
FROM appointments
WHERE appointment_date >= '2026-12-15';


