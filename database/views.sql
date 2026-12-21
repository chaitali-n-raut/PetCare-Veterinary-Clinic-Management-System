CREATE VIEW pet_owner_details AS
SELECT p.pet_id, p.pet_name, p.animal_type,
       o.owner_name, o.phone
FROM pets p
INNER JOIN owners o
ON p.owner_id = o.owner_id;



CREATE VIEW appointment_details AS
SELECT a.appointment_id, p.pet_name,
       d.doctor_name, a.appointment_date, a.status
FROM appointments a
INNER JOIN pets p ON a.pet_id = p.pet_id
INNER JOIN doctors d ON a.doctor_id = d.doctor_id;


CREATE VIEW clinic_revenue_summary AS
SELECT payment_status,
       COUNT(*) AS total_payments,
       SUM(amount) AS total_amount
FROM payments
GROUP BY payment_status;


SELECT * FROM pet_owner_details;

SELECT * FROM appointment_details;

SELECT * FROM clinic_revenue_summary;

