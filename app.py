
# from database import get_db_connection

# connection = get_db_connection()

# if connection:
#     print("Database:", connection.database)
#     connection.close()
#     print("Connection closed successfully.")




from flask import Flask, render_template
from database import get_db_connection

app = Flask(__name__)


@app.route("/")
def dashboard():
    connection = get_db_connection()

    if connection is None:
        return "Database connection failed."

    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT COUNT(*) AS total_owners FROM owners")
    owners = cursor.fetchone()["total_owners"]

    cursor.execute("SELECT COUNT(*) AS total_pets FROM pets")
    pets = cursor.fetchone()["total_pets"]

    cursor.execute("SELECT COUNT(*) AS total_doctors FROM doctors")
    doctors = cursor.fetchone()["total_doctors"]

    cursor.execute("SELECT COUNT(*) AS total_appointments FROM appointments")
    appointments = cursor.fetchone()["total_appointments"]

    cursor.close()
    connection.close()

    return render_template(
        "dashboard.html",
        owners=owners,
        pets=pets,
        doctors=doctors,
        appointments=appointments
    )



    

from flask import request, redirect, url_for


@app.route("/owners")
def owners():
    connection = get_db_connection()

    if connection is None:
        return "Database connection failed."

    cursor = connection.cursor(dictionary=True)

    # Get search text from the URL
    search_query = request.args.get("search", "").strip()

    # Search by owner name or phone number
    query = """
        SELECT *
        FROM owners
        WHERE owner_name LIKE %s
        OR phone LIKE %s
        ORDER BY owner_id DESC
    """

    search_value = "%" + search_query + "%"

    cursor.execute(query, (search_value, search_value))
    owner_list = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template(
        "owners.html",
        owners=owner_list,
        search_query=search_query
    )



@app.route("/owners/add", methods=["POST"])
def add_owner():
    name = request.form["owner_name"]
    phone = request.form["phone"]
    email = request.form.get("email")
    address = request.form.get("address")

    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute(
        """INSERT INTO owners
        (owner_name, phone, email, address)
        VALUES (%s, %s, %s, %s)""",
        (name, phone, email or None, address or None)
    )

    connection.commit()
    cursor.close()
    connection.close()

    return redirect(url_for("owners"))


@app.route("/owners/delete/<int:owner_id>", methods=["POST"])
def delete_owner(owner_id):
    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM owners WHERE owner_id = %s",
        (owner_id,)
    )

    connection.commit()
    cursor.close()
    connection.close()

    return redirect(url_for("owners"))

@app.route("/owners/edit/<int:owner_id>", methods=["POST"])
def edit_owner(owner_id):
    name = request.form["owner_name"]
    phone = request.form["phone"]
    email = request.form.get("email")
    address = request.form.get("address")

    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute(
        """UPDATE owners
        SET owner_name = %s, phone = %s,
            email = %s, address = %s
        WHERE owner_id = %s""",
        (name, phone, email or None, address or None, owner_id)
    )

    connection.commit()
    cursor.close()
    connection.close()

    return redirect(url_for("owners"))


@app.route("/pets")
def pets():
    connection = get_db_connection()

    if connection is None:
        return "Database connection failed."

    cursor = connection.cursor(dictionary=True)

    # Get search and filter values from the URL
    search_query = request.args.get("search", "").strip()
    selected_animal_type = request.args.get("animal_type", "").strip()

    # Build SQL query conditions
    query = """
        SELECT p.pet_id, p.pet_name, p.animal_type,
               p.breed, p.age, p.gender, p.weight,
               o.owner_name
        FROM pets p
        INNER JOIN owners o
        ON p.owner_id = o.owner_id
        WHERE 1=1
    """

    values = []

    # Search pets by name
    if search_query:
        query += " AND p.pet_name LIKE %s"
        values.append("%" + search_query + "%")

    # Filter pets by animal type
    if selected_animal_type:
        query += " AND p.animal_type = %s"
        values.append(selected_animal_type)

    query += " ORDER BY p.pet_id DESC"

    cursor.execute(query, tuple(values))
    pet_list = cursor.fetchall()

    # Fetch owners for the Add Pet form
    cursor.execute("""
        SELECT owner_id, owner_name
        FROM owners
        ORDER BY owner_name
    """)

    owner_list = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template(
        "pets.html",
        pets=pet_list,
        owners=owner_list,
        search_query=search_query,
        selected_animal_type=selected_animal_type
    )

@app.route("/pets/add", methods=["POST"])
def add_pet():
    owner_id = request.form["owner_id"]
    pet_name = request.form["pet_name"]
    animal_type = request.form["animal_type"]
    breed = request.form.get("breed") or None
    age = request.form.get("age") or None
    gender = request.form.get("gender") or None
    weight = request.form.get("weight") or None

    connection = get_db_connection()

    if connection is None:
        return "Database connection failed."

    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO pets
        (owner_id, pet_name, animal_type, breed, age, gender, weight)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    """, (
        owner_id, pet_name, animal_type,
        breed, age, gender, weight
    ))

    connection.commit()

    cursor.close()
    connection.close()

    return redirect(url_for("pets"))


@app.route("/pets/edit/<int:pet_id>", methods=["GET", "POST"])
def edit_pet(pet_id):
    connection = get_db_connection()

    if connection is None:
        return "Database connection failed."

    cursor = connection.cursor(dictionary=True)

    if request.method == "POST":
        cursor.execute("""
            UPDATE pets
            SET pet_name = %s,
                animal_type = %s,
                breed = %s,
                age = %s,
                gender = %s,
                weight = %s,
                owner_id = %s
            WHERE pet_id = %s
        """, (
            request.form["pet_name"],
            request.form["animal_type"],
            request.form.get("breed") or None,
            request.form.get("age") or None,
            request.form.get("gender") or None,
            request.form.get("weight") or None,
            request.form["owner_id"],
            pet_id
        ))

        connection.commit()
        cursor.close()
        connection.close()

        return redirect(url_for("pets"))

    cursor.execute(
        "SELECT * FROM pets WHERE pet_id = %s",
        (pet_id,)
    )
    pet = cursor.fetchone()

    cursor.execute("""
        SELECT owner_id, owner_name
        FROM owners
        ORDER BY owner_name
    """)
    owners = cursor.fetchall()

    cursor.close()
    connection.close()

    if pet is None:
        return "Pet not found.", 404

    return render_template(
        "edit_pet.html",
        pet=pet,
        owners=owners
    )


@app.route("/pets/delete/<int:pet_id>", methods=["POST"])
def delete_pet(pet_id):
    connection = get_db_connection()

    if connection is None:
        return "Database connection failed."

    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM pets WHERE pet_id = %s",
        (pet_id,)
    )

    connection.commit()

    cursor.close()
    connection.close()

    return redirect(url_for("pets"))



@app.route("/reports")
def reports():
    connection = get_db_connection()

    if connection is None:
        return "Database connection failed."

    cursor = connection.cursor(dictionary=True)

    # 1. Pets by Animal Type
    cursor.execute("""
        SELECT animal_type, COUNT(*) AS total_pets
        FROM pets
        GROUP BY animal_type
        ORDER BY total_pets DESC
    """)
    pet_report = cursor.fetchall()

    # 2. Pets by Owner
    cursor.execute("""
        SELECT o.owner_name, COUNT(p.pet_id) AS total_pets
        FROM owners o
        LEFT JOIN pets p ON o.owner_id = p.owner_id
        GROUP BY o.owner_id, o.owner_name
        ORDER BY total_pets DESC
    """)
    owner_report = cursor.fetchall()

    # 3. Doctor-wise Appointments
    cursor.execute("""
        SELECT d.doctor_name,
               COUNT(a.appointment_id) AS total_appointments
        FROM doctors d
        LEFT JOIN appointments a ON d.doctor_id = a.doctor_id
        GROUP BY d.doctor_id, d.doctor_name
        ORDER BY total_appointments DESC
    """)
    doctor_report = cursor.fetchall()

    # 4. Payment Summary
    cursor.execute("""
        SELECT payment_status,
               COUNT(*) AS total_payments,
               SUM(amount) AS total_amount,
               AVG(amount) AS average_amount
        FROM payments
        GROUP BY payment_status
    """)
    payment_report = cursor.fetchall()

    # 5. Upcoming Vaccinations
    cursor.execute("""
        SELECT p.pet_name, p.animal_type,
               v.vaccine_name, v.vaccination_date,
               v.next_due_date
        FROM vaccinations v
        INNER JOIN pets p ON v.pet_id = p.pet_id
        WHERE v.next_due_date >= CURDATE()
        ORDER BY v.next_due_date ASC
    """)
    vaccination_report = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template(
        "reports.html",
        pet_report=pet_report,
        owner_report=owner_report,
        doctor_report=doctor_report,
        payment_report=payment_report,
        vaccination_report=vaccination_report
    )
    

# DOCTORS
@app.route("/doctors")
def doctors():
    connection = get_db_connection()
    if connection is None:
        return "Database connection failed."

    cursor = connection.cursor(dictionary=True)
    cursor.execute("""
        SELECT doctor_id, doctor_name, specialization, phone, email
        FROM doctors
        ORDER BY doctor_name
    """)
    doctor_list = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template("doctors.html", doctors=doctor_list)


# SERVICES
@app.route("/services")
def services():
    connection = get_db_connection()
    if connection is None:
        return "Database connection failed."

    cursor = connection.cursor(dictionary=True)
    cursor.execute("""
        SELECT service_id, service_name, description, price
        FROM services
        ORDER BY service_name
    """)
    service_list = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template("services.html", services=service_list)


# APPOINTMENTS

@app.route("/appointments")
def appointments():
    connection = get_db_connection()

    if connection is None:
        return "Database connection failed."

    cursor = connection.cursor(dictionary=True)

    # Get filter values from the URL
    search_query = request.args.get("search", "").strip()
    selected_status = request.args.get("status", "").strip()
    date_from = request.args.get("date_from", "").strip()
    date_to = request.args.get("date_to", "").strip()

    # Base SQL query
    query = """
        SELECT
            a.appointment_id,
            p.pet_name,
            d.doctor_name,
            a.appointment_date,
            a.reason,
            a.status
        FROM appointments a
        INNER JOIN pets p ON a.pet_id = p.pet_id
        INNER JOIN doctors d ON a.doctor_id = d.doctor_id
        WHERE 1=1
    """

    values = []

    # Search by pet name
    if search_query:
        query += " AND p.pet_name LIKE %s"
        values.append("%" + search_query + "%")

    # Filter by appointment status
    if selected_status:
        query += " AND a.status = %s"
        values.append(selected_status)

    # Filter using a date range
    if date_from and date_to:
        query += " AND DATE(a.appointment_date) BETWEEN %s AND %s"
        values.extend([date_from, date_to])
    elif date_from:
        query += " AND DATE(a.appointment_date) >= %s"
        values.append(date_from)
    elif date_to:
        query += " AND DATE(a.appointment_date) <= %s"
        values.append(date_to)

    query += " ORDER BY a.appointment_date DESC"

    cursor.execute(query, tuple(values))
    appointment_list = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template(
        "appointments.html",
        appointments=appointment_list,
        search_query=search_query,
        selected_status=selected_status,
        date_from=date_from,
        date_to=date_to
    )



# TREATMENTS
@app.route("/treatments")
def treatments():
    connection = get_db_connection()
    if connection is None:
        return "Database connection failed."

    cursor = connection.cursor(dictionary=True)
    cursor.execute("""
        SELECT
            t.treatment_id,
            p.pet_name,
            t.diagnosis,
            t.treatment_notes,
            t.treatment_cost,
            t.treatment_date
        FROM treatments t
        INNER JOIN appointments a
            ON t.appointment_id = a.appointment_id
        INNER JOIN pets p
            ON a.pet_id = p.pet_id
        ORDER BY t.treatment_date DESC
    """)
    treatment_list = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template(
        "treatments.html",
        treatments=treatment_list
    )


# VACCINATIONS
@app.route("/vaccinations")
def vaccinations():
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    selected_filter = request.args.get("filter", "all")

    query = """
        SELECT
            vaccine_id,
            pet_name,
            vaccine_name,
            vaccination_date,
            next_due_date,
            CASE
                WHEN next_due_date IS NULL THEN 'Not Scheduled'
                WHEN next_due_date < CURDATE() THEN 'Overdue'
                WHEN next_due_date <= DATE_ADD(CURDATE(), INTERVAL 30 DAY) THEN 'Due Soon'
                ELSE 'Up to Date'
            END AS due_status
        FROM vaccinations
        INNER JOIN pets ON vaccinations.pet_id = pets.pet_id
    """

    if selected_filter == "upcoming":
        query += " WHERE next_due_date >= CURDATE()"

    elif selected_filter == "overdue":
        query += " WHERE next_due_date < CURDATE()"

    query += " ORDER BY next_due_date ASC"

    cursor.execute(query)
    vaccinations = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template(
        "vaccinations.html",
        vaccinations=vaccinations,
        selected_filter=selected_filter
    )


# PAYMENTS
@app.route("/payments")
def payments():
    connection = get_db_connection()
    if connection is None:
        return "Database connection failed."

    cursor = connection.cursor(dictionary=True)
    cursor.execute("""
        SELECT
            pay.payment_id,
            p.pet_name,
            pay.amount,
            pay.payment_date,
            pay.payment_method,
            pay.payment_status
        FROM payments pay
        INNER JOIN treatments t
            ON pay.treatment_id = t.treatment_id
        INNER JOIN appointments a
            ON t.appointment_id = a.appointment_id
        INNER JOIN pets p
            ON a.pet_id = p.pet_id
        ORDER BY pay.payment_date DESC
    """)
    payment_list = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template("payments.html", payments=payment_list)



# Start application LAST
if __name__ == "__main__":
    app.run(debug=True)