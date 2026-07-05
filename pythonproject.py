import mysql.connector

# ==========================================
# Database Connection & Setup
# ==========================================
print("""
======================================
  WELCOME TO SP HOSPITALS PVT. LTD.
======================================
""")

# Loop until a successful database connection is established
while True:
    try:
        passwd = input("ENTER THE DATABASE PASSWORD: ")
        mysql_conn = mysql.connector.connect(
            host="localhost",
            user="root",
            passwd=passwd
        )
        mycursor = mysql_conn.cursor()
        print("Database connected successfully!\n")
        break
    except mysql.connector.Error as err:
        print(f"Error: {err}")
        print("Please try again.\n")

# Create Database and Tables
mycursor.execute("CREATE DATABASE IF NOT EXISTS SP_hospitals")
mycursor.execute("USE SP_hospitals")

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

mycursor.execute("""
    CREATE TABLE IF NOT EXISTS user_data (
        username VARCHAR(30) PRIMARY KEY, 
        password VARCHAR(30) DEFAULT '000'
    )
""")
mysql_conn.commit()


# ==========================================
# Main Application Loop
# ==========================================
while True:
    print("""
    1. SIGN IN (LOGIN)
    2. SIGN UP (REGISTER)
    3. EXIT
    """)
    r = int(input("ENTER YOUR CHOICE: "))
    
    # --- REGISTRATION ---
    if r == 2:
        print("\n!!!!! PLEASE REGISTER YOURSELF !!!!!")
        u = input("ENTER YOUR PREFERRED USERNAME: ")
        p = input("ENTER YOUR PREFERRED PASSWORD (PASSWORD SHOULD BE STRONG!!!): ")
        
        try:
            mycursor.execute("INSERT INTO user_data (username, password) VALUES (%s, %s)", (u, p))
            mysql_conn.commit()
            print("\n!!!!! REGISTERED SUCCESSFULLY !!!!!!!!!!!\n")
        except mysql.connector.Error as err:
            print(f"Error: {err}")
            
        input("Enter any key to continue: ")
        
    # --- LOGIN ---
    elif r == 1:
        print("\n!!!!! (SIGN IN) !!!!!")
        un = input("ENTER THE USERNAME: ")
        ps = input("ENTER THE PASSWORD: ")
        
        mycursor.execute("SELECT password FROM user_data WHERE username = %s", (un,))
        row = mycursor.fetchone() 
        
        if row and row[0] == ps:
            print("\nLogin Successful!")
            
            # --- POST-LOGIN MENU ---
            while True:
                print("""
                1. ADMINISTRATION
                2. PATIENT (ADMISSION AND DISCHARGE PROCESS)
                3. SIGN OUT
                """)
                a = int(input("ENTER YOUR CHOICE: "))
                
                # --- ADMINISTRATION MENU ---
                if a == 1:
                    while True:
                        print("""
                        1. SHOW DETAILS
                        2. ADD NEW MEMBER
                        3. DELETE EXISTING ONE
                        4. GO BACK
                        """)
                        b = int(input("ENTER YOUR CHOICE: "))
                        
                        # 1. SHOW DETAILS
                        if b == 1:
                            print("""
                            1. DOCTOR DETAILS
                            2. NURSE DETAILS
                            3. OTHER WORKERS
                            """)
                            c = int(input("ENTER YOUR CHOICE: "))
                            
                            if c == 1:
                                mycursor.execute("SELECT * FROM doctor_details")
                                for i in mycursor.fetchall():
                                    k = ["NAME", "SPECIALISATION", "AGE", "ADDRESS", "CONTACT", "FEES", "MONTHLY SALARY"]
                                    print(dict(zip(k, list(i))))
                            elif c == 2:
                                mycursor.execute("SELECT * FROM nurse_details")
                                for i in mycursor.fetchall():
                                    k = ["NAME", "AGE", "ADDRESS", "CONTACT", "MONTHLY_SALARY"]
                                    print(dict(zip(k, list(i))))
                            elif c == 3:
                                mycursor.execute("SELECT * FROM other_workers_details")
                                for i in mycursor.fetchall():
                                    k = ["NAME", "AGE", "ADDRESS", "CONTACT", "MONTHLY_SALARY"]
                                    print(dict(zip(k, list(i))))
                                    
                        # 2. ADD NEW MEMBER
                        elif b == 2:
                            print("""
                            1. DOCTOR DETAILS
                            2. NURSE DETAILS
                            3. OTHER WORKERS
                            """)
                            c = int(input("ENTER YOUR CHOICE: "))
                            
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
                                
                        # 3. DELETE EXISTING ONE
                        elif b == 3:
                            print("""
                            1. DOCTOR DETAILS
                            2. NURSE DETAILS
                            3. OTHER WORKERS
                            """)
                            c = int(input("ENTER YOUR CHOICE: "))
                            
                            if c == 1:
                                name = input("ENTER DOCTOR'S NAME TO DELETE: ")
                                mycursor.execute("SELECT * FROM doctor_details WHERE name=%s", (name,))
                                row = mycursor.fetchall()
                                
                                if row:
                                    print(row)
                                    p = input("You really wanna delete this data? (y/n): ")
                                    if p.lower() == 'y':
                                        mycursor.execute("DELETE FROM doctor_details WHERE name=%s", (name,))
                                        mysql_conn.commit()
                                        print("DELETED SUCCESSFULLY")
                                else:
                                    print("Doctor not found.")
                                    
                        # 4. GO BACK
                        elif b == 4:
                            break
                            
                # --- PATIENT MENU (Now correctly aligned with if a == 1) ---
                elif a == 2:
                    while True:
                        print("""
                        1. SHOW PATIENT DETAILS
                        2. ADD NEW PATIENT
                        3. DISCHARGE PATIENT
                        4. EXIT
                        """)

                        p = int(input("ENTER YOUR CHOICE: "))

                        if p == 1:
                            mycursor.execute("SELECT * FROM patient_details")
                            for i in mycursor.fetchall():
                                k = ["NAME", "AGE", "ADDRESS", "DOCTOR RECOMMENDED"]
                                print(dict(zip(k, list(i))))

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

                        elif p == 3:
                            name = input("ENTER PATIENT NAME TO DISCHARGE: ")

                            mycursor.execute(
                                "DELETE FROM patient_details WHERE name=%s",
                                (name,)
                            )
                            mysql_conn.commit()
                            print("PATIENT DISCHARGED SUCCESSFULLY")

                        elif p == 4:
                            break
                            
                # --- SIGN OUT (Now correctly aligned with if a == 1 and elif a == 2) ---
                elif a == 3:
                    print("Signing out...")
                    break
                    
        else:
            print("Incorrect Username or Password. Try again.")

    # --- EXIT MAIN APPLICATION ---
    elif r == 3:
        print("Exiting application...")
        mycursor.close()
        mysql_conn.close()
        break
    