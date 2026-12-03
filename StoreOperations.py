import sys
import pymysql
from getpass import getpass
from InputHelpers import *

def enter_store_info(conn):
	""" 
	Handles all logic to add a store to the database
	Params:
		conn: Connection object
	"""
	try:
		print("\nPlease enter the following information about the store.")
		new_tuple = (
			prompt_for_string("Phone Number: "),
			prompt_for_string("Store Address: "),
		)
		conn.begin()
		with conn.cursor() as cur:
			sql_insert_emp = """
				INSERT INTO Store (PhoneNumber, StoreAddress)  
				VALUES (%s, %s); 
				"""
			lines_affected = cur.execute(sql_insert_emp, new_tuple)
			if lines_affected != 1:
				raise ValueError("Adding one tuple to store did not affect one row...")
	except (pymysql.MySQLError, ValueError) as e:
		conn.rollback()
		print(f"\nCould not add store (rolled back): {e}")
	else:
		conn.commit()
		print(f"\nStore added successfully.")

def update_store_info(conn):
	""" 
	Handles all logic to update a store in the database
	Params:
		conn: Connection object
	"""
	try:
		print("\nPlease enter the following information about the store.")
		new_tuple = (
			prompt_for_string("Phone Number: "),
			prompt_for_string("Store Address: "),
			prompt_for_string("StoreID: ")
		)
		conn.begin()
		with conn.cursor() as cur:
			sql_insert_emp = """
				UPDATE Store 
				SET PhoneNumber = %s, StoreAddress = %s
				WHERE StoreID = %s;  
				"""
			lines_affected = cur.execute(sql_insert_emp, new_tuple)
			if lines_affected != 1:
				raise ValueError("updating one tuple to store did not affect one row...")
	except (pymysql.MySQLError, ValueError) as e:
		conn.rollback()
		print(f"\nCould not update store (rolled back): {e}")
	else:
		conn.commit()
		print(f"\nStore update successfully.")   
    
def delete_store_info(conn):
	""" 
	Handles all logic to delete a store in the database
	Params:
		conn: Connection object
	"""
	try:
		print("\nPlease enter the store to delete.")
		new_tuple = (
			prompt_for_string("StoreID: "),
		)
		conn.begin()
		with conn.cursor() as cur:
			sql_insert_emp = """
				UPDATE Store 
				SET IsStoreActive = 0
				WHERE StoreID = %s; 
				"""
			lines_affected = cur.execute(sql_insert_emp, new_tuple)
			if lines_affected != 1:
				raise ValueError("deleting store did not affect one row...")
	except (pymysql.MySQLError, ValueError) as e:
		conn.rollback()
		print(f"\nCould not delete store (rolled back): {e}")
	else:
		conn.commit()
		print(f"\nStore deleted successfully.")  
	
def search_store_info(conn):
	"""
	Prints all contents of a selected row from store
	Params:
		conn: Connection object
	"""
	try:
		with conn.cursor() as cur:
			new_tuple = (
				prompt_for_string("StoreID: "),
			)
			sql_insert_emp = """
				SELECT * FROM Store 
				WHERE StoreID = %s; 
				"""
			cur.execute("DESCRIBE Store")
			col_names = [row[0] for row in cur.fetchall()];
			
			cur.execute(sql_insert_emp, new_tuple);
			row = cur.fetchone()
			for i in range(len(col_names)):
				print(col_names[i] + ":", row[i])

	except pymysql.MySQLError as e:
		print("could not read storeID: ", e)
	
	
