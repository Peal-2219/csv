import psycopg2
from psycopg2 import OperationalError

hostname = 'localhost'
database = 'demo'
username = 'odoo'
pwd = 'odoo'
port_id = 5432

try:
    conn = psycopg2.connect(
        host=hostname,
        dbname=database,
        user=username,
        password=pwd,
        port=port_id
    )

    cur = conn.cursor()

    print("Connection Successful!")

    cur.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id SERIAL PRIMARY KEY,
            name VARCHAR(100),
            age INT,
            course VARCHAR(100)
        );
    """)
    conn.commit()
    insert_query = """
        INSERT INTO students (name, age, course)
        VALUES (%s, %s, %s);
    """

    values = ('Peal', 20, 'Python')

    cur.execute(insert_query, values)
    conn.commit()

    print("Record Inserted Successfully!")

    cur.execute("SELECT * FROM students;")
    records = cur.fetchall()

    print("\nStudent Records:")
    for row in records:
        print(row)

except OperationalError as e:
    print("Connection Failed!")
    print("Error:", e)

finally:
    if 'conn' in locals() and conn:
        cur.close()
        conn.close()
        print("\n Connection Closed.")