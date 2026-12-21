SELECT status, COUNT(*) AS total_appointments
FROM appointments
GROUP BY status;


SELECT d.doctor_name,
       COUNT(a.appointment_id) AS total_appointments
FROM doctors d
LEFT JOIN appointments a ON d.doctor_id = a.doctor_id
GROUP BY d.doctor_id, d.doctor_name
ORDER BY total_appointments DESC;


SELECT payment_status,
       COUNT(*) AS total_transactions,
       SUM(amount) AS total_amount
FROM payments
GROUP BY payment_status;


SELECT p.pet_name, v.vaccine_name, v.next_due_date
FROM vaccinations v
JOIN pets p ON v.pet_id = p.pet_id
WHERE v.next_due_date >= CURDATE()
ORDER BY v.next_due_date;


SELECT s.service_name,
       SUM(aps.quantity) AS total_bookings
FROM services s
JOIN appointment_services aps ON s.service_id = aps.service_id
GROUP BY s.service_id, s.service_name
ORDER BY total_bookings DESC;


SELECT p.pet_name, t.diagnosis,
       t.treatment_cost, t.treatment_date
FROM treatments t
JOIN appointments a ON t.appointment_id = a.appointment_id
JOIN pets p ON a.pet_id = p.pet_id
ORDER BY t.treatment_date DESC;


