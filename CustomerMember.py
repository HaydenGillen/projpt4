import sys
import pymysql
from getpass import getpass
from InputHelpers import *

def create_customer(conn):
	""" 
	Handles all logic to add a customer to the database
	Params:
		conn: Connection object
	"""
	try:
		conn.begin()
		with conn.cursor() as cur:
			sql_insert_emp = """
				INSERT INTO Customer VALUES(DEFAULT);  
				"""
			lines_affected = cur.execute(sql_insert_emp)
			if lines_affected != 1:
				raise ValueError("Adding customer did not affect one row...")
	except (pymysql.MySQLError, ValueError) as e:
		conn.rollback()
		print(f"\nCould not add customer (rolled back): {e}")
	else:
		conn.commit()
		print(f"\nCustomer added successfully.")
		
def enter_member_info(conn):
    """
    Handles all logic to add a member to the database
    Params:
        conn: Connection object
    """
    try:
        print("\nPlease enter the following information about the member.")
        new_tuple = (
            prompt_for_string("First Name: "),
            prompt_for_string("Last Name: "),
            prompt_for_string("Email: "),
            prompt_for_string("Phone Number: "),
            prompt_for_string("Address: "),
            prompt_for_int("Active Status (1 = active, 0 = inactive): "),
            prompt_for_string("Sign Up Date (YYYY-MM-DD): "),
            prompt_for_int("Signed Up At Store ID: "),
            prompt_for_int("Assisting Staff ID: "),
        )

        conn.begin()
        with conn.cursor() as cur:

            # Create the customer first
            sql_insert_customer = """
                INSERT INTO Customer VALUES (DEFAULT);
                """
            cur.execute(sql_insert_customer)

            # Retrieve the generated CustomerID
            customer_id = cur.lastrowid

            # Add the CustomerID to the beginning of the tuple
            new_tuple = (customer_id,) + new_tuple

            # Create the member using the same CustomerID
            sql_insert_emp = """
                INSERT INTO Member (
                    CustomerID, FirstName, LastName, Email,
                    Phone, Address, ActiveStatus, SignUpDate,
                    SignedUpAtStoreID, AssistsStaffID
                )
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s);
                """

            lines_affected = cur.execute(sql_insert_emp, new_tuple)

            if lines_affected != 1:
                raise ValueError(
                    "Adding one tuple to member did not affect one row..."
                )

    except (pymysql.MySQLError, ValueError) as e:
        conn.rollback()
        print(f"\nCould not add member (rolled back): {e}")
    else:
        conn.commit()
        print(f"\nMember added successfully.")
    
def update_member_info(conn):
	""" 
	Handles all logic to update a member in the database
	Params:
		conn: Connection object
	"""
	try:
		print("\nPlease enter the following information about the member.")
		new_tuple = (
			prompt_for_string("First Name: "),
			prompt_for_string("Last Name: "),
			prompt_for_string("Email: "),
			prompt_for_string("Phone Number: "),
			prompt_for_string("Address: "),
			prompt_for_int("Active Status (1 = active, 0 = inactive): "),
			prompt_for_string("Sign Up Date (YYYY-MM-DD): "),
			prompt_for_int("Signed Up At Store ID: "),
			prompt_for_int("Assisting Staff ID: "),
			prompt_for_int("CustomerID: "),    
		)
		conn.begin()
		with conn.cursor() as cur:
			sql_insert_emp = """
				UPDATE Member  
				SET firstName = %s, lastName = %s, email = %s, 	phone = %s, address = %s, activeStatus = %s, signUpDate = 	%s, signedUpAtStoreID = %s, assistsStaffID = %s 
				WHERE CustomerID = %s; 
				"""
			lines_affected = cur.execute(sql_insert_emp, new_tuple)
			if lines_affected != 1:
				raise ValueError("updating member did not affect one row...")
	except (pymysql.MySQLError, ValueError) as e:
		conn.rollback()
		print(f"\nCould not update member (rolled back): {e}")
	else:
		conn.commit()
		print(f"\nMember updated successfully.")
	
def delete_customer_member_info(conn):
	""" 
	Handles all logic to delete a member in the database
	Params:
		conn: Connection object
	"""
	try:
		print("\nPlease enter the memeber to delete.")
		new_tuple = (
			prompt_for_string("CustomerID: "),
		)
		conn.begin()
		with conn.cursor() as cur:
			sql_insert_emp = """
				UPDATE Member 
				SET activeStatus = 0 
				WHERE CustomerID = %s; 
				"""
			lines_affected = cur.execute(sql_insert_emp, new_tuple)
			if lines_affected != 1:
				raise ValueError("deleting Member did not affect one row...")
	except (pymysql.MySQLError, ValueError) as e:
		conn.rollback()
		print(f"\nCould not delete member (rolled back): {e}")
	else:
		conn.commit()
		print(f"\nMember deleted successfully.")  
	
def search_customer_member_info(conn):
	"""
	Prints all contents of a selected row from member
	Params:
		conn: Connection object
	"""
	try:
		with conn.cursor() as cur:
			new_tuple = (
				prompt_for_string("CustomerID: "),
			)
			sql_insert_emp = """
				SELECT * FROM Member
				WHERE CustomerID = %s;  
				"""
			cur.execute("DESCRIBE Member")
			col_names = [row[0] for row in cur.fetchall()];
			
			cur.execute(sql_insert_emp, new_tuple);
			row = cur.fetchone()
			for i in range(len(col_names)):
				print(col_names[i] + ":", row[i])

	except pymysql.MySQLError as e:
		print("could not read CustomerID: ", e)