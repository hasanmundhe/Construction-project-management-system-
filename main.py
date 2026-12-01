import sqlite3
from pathlib import Path

DB_NAME = Path(__file__).with_name("construction_project.db")


def connect_db():
    return sqlite3.connect(DB_NAME)


def create_tables():
    with connect_db() as conn:
        cur = conn.cursor()
        cur.execute("""
            CREATE TABLE IF NOT EXISTS projects (
                project_id INTEGER PRIMARY KEY AUTOINCREMENT,
                project_name TEXT NOT NULL,
                location TEXT NOT NULL,
                budget REAL NOT NULL,
                planned_cost REAL NOT NULL,
                actual_cost REAL NOT NULL,
                completion REAL NOT NULL
            )
        """)
        cur.execute("""
            CREATE TABLE IF NOT EXISTS materials (
                material_id INTEGER PRIMARY KEY AUTOINCREMENT,
                project_id INTEGER NOT NULL,
                material_name TEXT NOT NULL,
                quantity REAL NOT NULL,
                unit TEXT NOT NULL,
                unit_rate REAL NOT NULL,
                FOREIGN KEY (project_id) REFERENCES projects(project_id)
            )
        """)
        cur.execute("""
            CREATE TABLE IF NOT EXISTS progress_monitoring (
                progress_id INTEGER PRIMARY KEY AUTOINCREMENT,
                project_id INTEGER NOT NULL,
                activity TEXT NOT NULL,
                completion REAL NOT NULL,
                FOREIGN KEY (project_id) REFERENCES projects(project_id)
            )
        """)
        conn.commit()


def add_sample_project():
    with connect_db() as conn:
        cur = conn.cursor()
        cur.execute("SELECT COUNT(*) FROM projects")
        if cur.fetchone()[0] == 0:
            cur.execute("""
                INSERT INTO projects
                (project_name, location, budget, planned_cost, actual_cost, completion)
                VALUES (?, ?, ?, ?, ?, ?)
            """, ("G+1 Residential Building", "Pune", 2500000, 2460000, 1179000, 38.93))
            project_id = cur.lastrowid

            materials = [
                (project_id, "Cement", 300, "bags", 420),
                (project_id, "Steel", 8, "tonnes", 65000),
                (project_id, "Sand", 1000, "cu.ft", 65),
                (project_id, "Coarse Aggregate", 800, "cu.ft", 55),
            ]
            cur.executemany("""
                INSERT INTO materials
                (project_id, material_name, quantity, unit, unit_rate)
                VALUES (?, ?, ?, ?, ?)
            """, materials)

            activities = [
                (project_id, "Site preparation", 100),
                (project_id, "Foundation", 75),
                (project_id, "Plinth work", 40),
                (project_id, "Superstructure", 15),
            ]
            cur.executemany("""
                INSERT INTO progress_monitoring
                (project_id, activity, completion)
                VALUES (?, ?, ?)
            """, activities)
            conn.commit()


def show_dashboard():
    with connect_db() as conn:
        cur = conn.cursor()
        cur.execute("""
            SELECT project_id, project_name, location, budget,
                   planned_cost, actual_cost, completion
            FROM projects
        """)
        rows = cur.fetchall()

    if not rows:
        print("\nNo projects found.")
        return

    print("\n--- PROJECT DASHBOARD ---")
    for row in rows:
        pid, name, location, budget, planned, actual, completion = row
        variance = planned - actual
        remaining = budget - actual
        print(f"\nProject ID: {pid}")
        print(f"Project: {name}")
        print(f"Location: {location}")
        print(f"Budget: Rs. {budget:,.2f}")
        print(f"Planned cost: Rs. {planned:,.2f}")
        print(f"Actual cost: Rs. {actual:,.2f}")
        print(f"Cost difference (planned - actual): Rs. {variance:,.2f}")
        print(f"Budget remaining (budget - actual): Rs. {remaining:,.2f}")
        print(f"Physical progress: {completion:.2f}%")


def show_materials():
    with connect_db() as conn:
        cur = conn.cursor()
        cur.execute("""
            SELECT p.project_name, m.material_name, m.quantity, m.unit,
                   m.unit_rate, (m.quantity * m.unit_rate) AS total_cost
            FROM materials m
            JOIN projects p ON p.project_id = m.project_id
            ORDER BY m.material_id
        """)
        rows = cur.fetchall()

    print("\n--- MATERIAL REGISTER ---")
    if not rows:
        print("No materials found.")
        return
    for project, name, qty, unit, rate, total in rows:
        print(f"{project} | {name}: {qty:g} {unit} x Rs.{rate:,.2f} = Rs.{total:,.2f}")


def show_progress():
    with connect_db() as conn:
        cur = conn.cursor()
        cur.execute("""
            SELECT p.project_name, pm.activity, pm.completion
            FROM progress_monitoring pm
            JOIN projects p ON p.project_id = pm.project_id
            ORDER BY pm.progress_id
        """)
        rows = cur.fetchall()

    print("\n--- WORK PROGRESS ---")
    if not rows:
        print("No progress records found.")
        return
    for project, activity, completion in rows:
        print(f"{project} | {activity}: {completion:.1f}%")


def add_material():
    print("\n--- ADD MATERIAL ---")
    try:
        project_id = int(input("Project ID: "))
        name = input("Material name: ").strip()
        quantity = float(input("Quantity: "))
        unit = input("Unit (e.g. bags, kg, cu.ft): ").strip()
        rate = float(input("Rate per unit (Rs.): "))
        if not name or not unit or quantity <= 0 or rate < 0:
            raise ValueError
    except ValueError:
        print("Invalid input. Please enter a valid ID, name, quantity and rate.")
        return

    with connect_db() as conn:
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO materials
            (project_id, material_name, quantity, unit, unit_rate)
            VALUES (?, ?, ?, ?, ?)
        """, (project_id, name, quantity, unit, rate))
        if cur.rowcount:
            conn.commit()
            print("Material added successfully.")
        else:
            print("Could not add material. Check the Project ID.")


def main():
    create_tables()
    add_sample_project()

    while True:
        print("\n==============================================")
        print(" CONSTRUCTION PROJECT MANAGEMENT SYSTEM")
        print("==============================================")
        print("1. View project dashboard")
        print("2. View material register")
        print("3. View work progress")
        print("4. Add a material")
        print("5. Exit")
        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            show_dashboard()
        elif choice == "2":
            show_materials()
        elif choice == "3":
            show_progress()
        elif choice == "4":
            add_material()
        elif choice == "5":
            print("Thank you for using the system.")
            break
        else:
            print("Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
