import mysql.connector
import numpy as np

print("Before Connect")

try:
    conn = mysql.connector.connect(
        host="127.0.0.1",
        port=3306,
        user="root",
        password="root",
        database="employee_db",
        use_pure=True
    )
    cursor =conn.cursor()

    print("Connected!")
    # cursor.close()
    # conn.close()

    # print("Connection Closed")
except Exception as e:
    print("Error:", repr(e))

def add_employee():
    emp_id = int(input("Enter the ID"))
    emp_name = input("Enter Employee Name")
    department = input("Enter Department")
    sales = float(input("Enter The Sales"))

    query = """
    INSERT INTO employees
    VALUES(%s,%s,%s,%s)
    """

    values = (emp_id, emp_name, department, sales)

    cursor.execute(query, values)
    conn.commit()

    print("Employee Added Successfully")

def view_employee():
    query = """
    SELECT * FROM employees
"""
    cursor.execute(query)
    data = cursor.fetchall()
    print(data)
    print(type(data))

def search_employee():
    emp_id = int(input("Enter The ID "))
    query = """
    SELECT * FROM employees
    WHERE emp_id = %s
    """
    cursor.execute(query,(emp_id,))
    data = cursor.fetchone()
    print(data)

def update_employee():
    emp_id= int(input("Enter the employee id "))
    update_value =float(input("Enter the update value "))

    query = """
    UPDATE employees
    SET sales = %s
    WHERE emp_id = %s
    """
    values = (update_value, emp_id)
    cursor.execute(query, values)
    conn.commit()
    print("Updated Succesfully ")

def delete_employee():
    emp_id= int(input("Enter the id "))
    query = """
    DELETE FROM employees
    WHERE emp_id = %s
    """
    cursor.execute(query,(emp_id,))
    conn.commit()
    print("Deleted Succesfully", emp_id)

def sales_analyis():
    query = """
    SELECT sales FROM employees
    """
    cursor.execute(query)
    data=cursor.fetchall()
    sales = np.array([row[0] for row in data])
    print("Sales Analysis ", sales)
    print("Avg Sales ", np.mean(sales))
    print("max Sales ", np.max(sales))
    print("min Sales ", np.min(sales))
    print("sum of sales",np.sum(sales))



while True:

    print("""
    1. Add Employee
    2. View Employee
    3. Update Employee
    4. Delete Employee
    5. Sales Analysis
    6. Exit
    """)

    try:
        choice = int(input("Enter your choice: "))

    except ValueError:
        print("❌ Please enter a valid number.")
        continue   # goes back to menu

    if choice == 1:
        add_employee()

    elif choice == 2:
        view_employee()

    elif choice == 3:
        update_employee()

    elif choice == 4:
        delete_employee()

    elif choice == 5:
        sales_analyis()

    elif choice == 6:
        print("=== Thank You For Your Visit ===")
        break

    else:
        print("❌ Invalid choice, try again")




