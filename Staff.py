import sys
import pymysql
from getpass import getpass
from InputHelpers import *

#Enter a new staff member into the database
def enter_staff_info(conn):
    try:
        print("\nPlease enter the following information about the staff.")
        new_tuple = (
            prompt_for_string("Name: "),
            prompt_for_int("Age: "),
            prompt_for_string("Home Address: "),
            prompt_for_string("Job Title: "),
            prompt_for_string("Phone Number (XXX-XXX-XXXX): "),
            prompt_for_string("Email Address: "),
            prompt_for_string("Time of Employment (YYYY-MM-DD): ")
        )

        conn.begin()
        with conn.cursor() as cur:
            sql_insert_emp = """
                INSERT INTO Staff
                (Name, Age, HomeAddress, JobTitle, PhoneNumber,
                 EmailAddress, TimeOfEmployment)
                VALUES (%s, %s, %s, %s, %s, %s, %s);
                """
            line_affected = cur.execute(sql_insert_emp, new_tuple)

            if line_affected != 1:
                raise ValueError(
                    "Adding one tuple to Staff did not affect one row..."
                )

    except (pymysql.MySQLError, ValueError) as e:
        conn.rollback()
        print(f"\nCould not add staff (rolled back): {e}")
    else:
        conn.commit()
        print("Staff added successfully.")
	
#Update an existing staff member's information in the database
def update_staff_info(conn):
	try:
		print("\nPlease enter the following information about the staff to update.")
		staff_id = prompt_for_int("Staff ID: ")
		new_tuple = (
			prompt_for_string("Name: "),
			prompt_for_int("Age: "),
			prompt_for_string("Home Address: "),
			prompt_for_string("Job Title: "),
			prompt_for_string("Phone Number (XXX-XXX-XXXX): "),
			prompt_for_string("Email Address: "),
			prompt_for_string("Time of Employment (YYYY-MM-DD): "),
			staff_id
		)

		conn.begin()
		with conn.cursor() as cur:
			sql_update_emp = """
				UPDATE Staff
				SET Name=%s, Age=%s, HomeAddress=%s, JobTitle=%s,
					PhoneNumber=%s, EmailAddress=%s, TimeOfEmployment=%s
				WHERE StaffID=%s;
				"""
			line_affected = cur.execute(sql_update_emp, new_tuple)

			if line_affected != 1:
				raise ValueError(
					"Updating one tuple in Staff did not affect one row..."
				)
	except (pymysql.MySQLError, ValueError) as e:
		conn.rollback()
		print(f"\nCould not update staff (rolled back): {e}")
	else:
		conn.commit()
		print("Staff updated successfully.")
	
#Delete an existing staff member from the database
def delete_staff_info(conn):
	try:
		print("\nPlease enter the following information about the staff to delete.")
		staff_id = prompt_for_int("Staff ID: ")

		conn.begin()
		with conn.cursor() as cur:
			sql_delete_emp = """
				UPDATE Staff SET isActive = 0
				WHERE StaffID=%s;
				"""
			line_affected = cur.execute(sql_delete_emp, (staff_id,))

			if line_affected != 1:
				raise ValueError(
					"Deleting one tuple in Staff did not affect one row..."
				)
	except (pymysql.MySQLError, ValueError) as e:
		conn.rollback()
		print(f"\nCould not delete staff (rolled back): {e}")
	else:
		conn.commit()
		print("Staff deleted successfully.")
	
#Find an existing staff member in the database
def search_staff_info(conn):
	try:
		print("\nPlease enter the following information about the staff to search.")
		staff_id = prompt_for_int("Staff ID: ")

		with conn.cursor() as cur:
			sql_search_emp = """
				SELECT * FROM Staff
				WHERE StaffID=%s;
				"""
			cur.execute(sql_search_emp, (staff_id,))
			result = cur.fetchone()

			if result is None:
				print("No staff found with that ID.")
			else:
				print("Staff found:", result)
	except pymysql.MySQLError as e:
		print(f"\nCould not search for staff: {e}")