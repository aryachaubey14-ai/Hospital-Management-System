import mysql.connector

# ==========================================
# Database Connection & Setup
# ==========================================
print("""
======================================
  WELCOME TO SP HOSPITALS PVT. LTD.
======================================
""")

# Loop continuously until the user provides the correct database password
# and a successful connection is established.
while True:
    try:
        passwd = input("ENTER THE DATABASE PASSWORD: ")
        # Attempt to connect to the local MySQL server
        mysql_conn = mysql.connector.connect(
            host="localhost",
            user="root",
            passwd=passwd
        )
        # Create a cursor object to execute SQL commands
        mycursor = mysql_conn.cursor()
        print("Database connected successfully!\n")
        break # Exit the connection loop on success
    except mysql.connector.Error as err:
        # Catch any connection errors (like a wrong password) and prompt again
        print(f"Error: {err}")
        print("Please try again.\n")

# --- Initialize Database and Tables ---
# Create the main database if it hasn't been created yet
mycursor.execute("CREATE DATABASE IF NOT EXISTS SP_hospitals")
mycursor.execute("USE SP_hospitals") # Select the database to use

# Create tables for different hospital entities. 
# 'IF NOT EXISTS' prevents errors if the code is run multiple times.
mycursor.execute("""
    CREATE TABLE IF NOT EXISTS patient_details (
        name VARCHAR(30) PRIMARY KEY, 
        age INT(3), 
        address VARCHAR(50), 
        doctor_recommended VARCHAR(30)
    )
""")

mycursor.execute("""
    CREATE TABLE IF NOT EXISTS doctor_details (
        name VARCHAR(30) PRIMARY KEY, 
        specialisation VARCHAR(40),
        age INT(3), 
        address VARCHAR(50), 
        contact VARCHAR(15), 
        fees INT(10), 
        monthly_salary INT(10)
    )
""")

mycursor.execute("""
    CREATE TABLE IF NOT EXISTS nurse_details (
        name VARCHAR(30) PRIMARY KEY, 
        age INT(3), 
        address VARCHAR(50), 
        contact VARCHAR(15), 
        monthly_salary INT(10)
    )
""")

mycursor.execute("""
    CREATE TABLE IF NOT EXISTS other_workers_details (
        name VARCHAR(30) PRIMARY KEY, 
        age INT(3), 
        address VARCHAR(50), 
        contact VARCHAR(15), 
        monthly_salary INT(10)
    )
""")

# Table to store application user credentials
mycursor.execute("""
    CREATE TABLE IF NOT EXISTS user_data (
        username VARCHAR(30) PRIMARY KEY, 
        password VARCHAR(30) DEFAULT '000'
    )
""")
# Commit the table creations to the database
mysql_conn.commit()


# ==========================================
# Main Application Loop
# ==========================================
# This is the outermost loop that keeps the program running until the user chooses to exit.
while True:
    print("""
    1. SIGN IN (LOGIN)
    2. SIGN UP (REGISTER)
    3. EXIT
    """)
    r = int(input("ENTER YOUR CHOICE: "))
    
    # --- REGISTRATION BLOCK ---
    if r == 2:
        print("\n!!!!! PLEASE REGISTER YOURSELF !!!!!")
        u = input("ENTER YOUR PREFERRED USERNAME: ")
        p = input("ENTER YOUR PREFERRED PASSWORD (PASSWORD SHOULD BE STRONG!!!): ")
        
        try:
            # Use parameterized queries (%s) to insert data safely and prevent SQL injection
            mycursor.execute("INSERT INTO user_data (username, password) VALUES (%s, %s)", (u, p))
            mysql_conn.commit() # Save the new user to the database
            print("\n!!!!! REGISTERED SUCCESSFULLY !!!!!!!!!!!\n")
        except mysql.connector.Error as err:
            # Handle cases where the username might already exist (since it's a Primary Key)
            print(f"Error: {err}")
            
        input("Enter any key to continue: ")
        
    # --- LOGIN BLOCK ---
    elif r == 1:
        print("\n!!!!! (SIGN IN) !!!!!")
        un = input("ENTER THE USERNAME: ")
        ps = input("ENTER THE PASSWORD: ")
        
        # Retrieve the password for the entered username
        mycursor.execute("SELECT password FROM user_data WHERE username = %s", (un,))
        row = mycursor.fetchone() # Fetch a single record
        
        # Check if the user exists and if the entered password matches the database
        if row and row[0] == ps:
            print("\nLogin Successful!")
            
            # --- POST-LOGIN MENU (Main Dashboard) ---
            # This loop keeps the logged-in user inside the system until they sign out
            while True:
                print("""
                1. ADMINISTRATION
                2. PATIENT (ADMISSION AND DISCHARGE PROCESS)
                3. SIGN OUT
                """)
                a = int(input("ENTER YOUR CHOICE: "))
                
                # --- ADMINISTRATION MENU ---
                if a == 1:
                    while True: # Loop for admin tasks
                        print("""
                        1. SHOW DETAILS
                        2. ADD NEW MEMBER
                        3. DELETE EXISTING ONE
                        4. GO BACK
                        """)
                        b = int(input("ENTER YOUR CHOICE: "))
                        
                        # Sub-menu: 1. SHOW DETAILS (Read operations)
                        if b == 1:
                            print("""
                            1. DOCTOR DETAILS
                            2. NURSE DETAILS
                            3. OTHER WORKERS
                            """)
                            c = int(input("ENTER YOUR CHOICE: "))
                            
                            # Display Doctors
                            if c == 1:
                                mycursor.execute("SELECT * FROM doctor_details")
                                for i in mycursor.fetchall(): # Loop through all retrieved rows
                                    # Create a dictionary by zipping column headers with the row data for clean printing
                                    k = ["NAME", "SPECIALISATION", "AGE", "ADDRESS", "CONTACT", "FEES", "MONTHLY SALARY"]
                                    print(dict(zip(k, list(i))))
                                    
                            # Display Nurses
                            elif c == 2:
                                mycursor.execute("SELECT * FROM nurse_details")
                                for i in mycursor.fetchall():
                                    k = ["NAME", "AGE", "ADDRESS", "CONTACT", "MONTHLY_SALARY"]
                                    print(dict(zip(k, list(i))))
                                    
                            # Display Other Workers
                            elif c == 3:
                                mycursor.execute("SELECT * FROM other_workers_details")
                                for i in mycursor.fetchall():
                                    k = ["NAME", "AGE", "ADDRESS", "CONTACT", "MONTHLY_SALARY"]
                                    print(dict(zip(k, list(i))))
                                    
                        # Sub-menu: 2. ADD NEW MEMBER (Insert operations)
                        elif b == 2:
                            print("""
                            1. DOCTOR DETAILS
                            2. NURSE DETAILS
                            3. OTHER WORKERS
                            """)
                            c = int(input("ENTER YOUR CHOICE: "))
                            
                            # Add Doctor
                            if c == 1:
                                name = input("ENTER DR. NAME: ")
                                spe = input("ENTER SPECIALISATION: ")
                                age = int(input("ENTER AGE: "))
                                add = input("ENTER ADDRESS: ")
                                cont = input("ENTER CONTACT NO.: ")
                                fees = int(input("ENTER FEES: "))
                                ms = int(input("ENTER MONTHLY SALARY: "))
                                
                                query = "INSERT INTO doctor_details VALUES (%s, %s, %s, %s, %s, %s, %s)"
                                mycursor.execute(query, (name, spe, age, add, cont, fees, ms))
                                mysql_conn.commit()
                                print("SUCCESSFULLY ADDED")
                                
                            # Add Nurse
                            elif c == 2:
                                name = input("ENTER NURSE NAME: ")
                                age = int(input("ENTER AGE: "))
                                add = input("ENTER ADDRESS: ")
                                cont = input("ENTER CONTACT NO.: ")
                                ms = int(input("ENTER MONTHLY SALARY: "))
                                
                                query = "INSERT INTO nurse_details VALUES (%s, %s, %s, %s, %s)"
                                mycursor.execute(query, (name, age, add, cont, ms))
                                mysql_conn.commit()
                                print("SUCCESSFULLY ADDED")
                                
                            # Add Worker
                            elif c == 3:
                                name = input("ENTER WORKER NAME: ")
                                age = int(input("ENTER AGE: "))
                                add = input("ENTER ADDRESS: ")
                                cont = input("ENTER CONTACT NO.: ")
                                ms = int(input("ENTER MONTHLY SALARY: "))
                                
                                query = "INSERT INTO other_workers_details VALUES (%s, %s, %s, %s, %s)"
                                mycursor.execute(query, (name, age, add, cont, ms))
                                mysql_conn.commit()
                                print("SUCCESSFULLY ADDED")
                                
                        # Sub-menu: 3. DELETE EXISTING ONE (Delete operations)
                        elif b == 3:
                            print("""
                            1. DOCTOR DETAILS
                            2. NURSE DETAILS
                            3. OTHER WORKERS
                            """)
                            c = int(input("ENTER YOUR CHOICE: "))
                            
                            if c == 1:
                                name = input("ENTER DOCTOR'S NAME TO DELETE: ")
                                # First, search for the doctor to ensure they exist
                                mycursor.execute("SELECT * FROM doctor_details WHERE name=%s", (name,))
                                row = mycursor.fetchall()
                                
                                if row:
                                    print(row)
                                    # Ask for confirmation before deleting
                                    p = input("You really wanna delete this data? (y/n): ")
                                    if p.lower() == 'y':
                                        mycursor.execute("DELETE FROM doctor_details WHERE name=%s", (name,))
                                        mysql_conn.commit()
                                        print("DELETED SUCCESSFULLY")
                                else:
                                    print("Doctor not found.")
                                    
                        # Sub-menu: 4. GO BACK
                        elif b == 4:
                            break # Exits the Administration loop and goes back to the Post-Login menu
                            
                # --- PATIENT MENU ---
                elif a == 2:
                    while True: # Loop for patient management
                        print("""
                        1. SHOW PATIENT DETAILS
                        2. ADD NEW PATIENT
                        3. DISCHARGE PATIENT
                        4. EXIT
                        """)

                        p = int(input("ENTER YOUR CHOICE: "))

                        # Display Patients
                        if p == 1:
                            mycursor.execute("SELECT * FROM patient_details")
                            for i in mycursor.fetchall():
                                k = ["NAME", "AGE", "ADDRESS", "DOCTOR RECOMMENDED"]
                                print(dict(zip(k, list(i))))

                        # Register new patient
                        elif p == 2:
                            name = input("ENTER NAME: ")
                            age = int(input("ENTER AGE: "))
                            address = input("ENTER ADDRESS: ")
                            doctor = input("ENTER DOCTOR RECOMMENDED: ")

                            query = """
                            INSERT INTO patient_details
                            VALUES (%s,%s,%s,%s)
                            """
                            mycursor.execute(query, (name, age, address, doctor))
                            mysql_conn.commit()
                            print("REGISTERED SUCCESSFULLY")

                        # Discharge (delete) patient
                        elif p == 3:
                            name = input("ENTER PATIENT NAME TO DISCHARGE: ")
                            mycursor.execute(
                                "DELETE FROM patient_details WHERE name=%s",
                                (name,)
                            )
                            mysql_conn.commit()
                            print("PATIENT DISCHARGED SUCCESSFULLY")

                        # Go back
                        elif p == 4:
                            break # Exits Patient loop, returns to Post-Login menu
                            
                # --- SIGN OUT ---
                elif a == 3:
                    print("Signing out...")
                    break # Exits the Post-Login loop, returning the user to the Main Screen
                    
        else:
            print("Incorrect Username or Password. Try again.")

    # --- EXIT MAIN APPLICATION ---
    elif r == 3:
        print("Exiting application...")
        # Clean up database connections before closing the program
        mycursor.close()
        mysql_conn.close()
        break # Breaks the outermost loop, ending the python script completely
    