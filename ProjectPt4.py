import sys
import pymysql
from getpass import getpass
from StoreOperations import *
from CustomerMember import *


####################
# GLOBAL CONSTANTS #
####################

OPERATIONS = {
	0: "Information Processing",
	1: "Inventory Records",
	2: "Billing and Transaction Records",
	3: "Reports", 
}

INFO_PROCESSING_OPTIONS = {
	0: "basic information about stores",
	1: "basic information about customers/members",
	2: "basic information about staff",
}

INVENTORY_OPTIONS = {
	0: "basic information about products ",
	1: "basic information about discounts",
	2: "change or search inventory for specific product",   
}

EUDS_OPTIONS = {
	0: "Enter",
	1: "Update",
	2: "Delete",
	3: "Search",
}

EUDS_OPTIONS_FOR_CUSTOMER_MEMBER = {
	0: "Create customer",
	1: "Enter member",
	2: "Update Member",
	3: "Delete Customer/Member",
	4: "Search Customer/Member",
    
}

IRS_OPTIONS = {
	0: "Increase",
	1: "Remove",
	2: "Search",
}

BILL_TRANSACT_OPTIONS = {
	0: "generate rewards notice for member",
	1: "generate rewards checks for employee",
	2: "make transaction and calculate total",
}
QUIT = 100
DATABASE = 'MuskieCo'
HOST = 'localhost'

########
# MAIN #
########

def main():
	# establish DB connection
	conn = create_connection()
	if conn is None:
		sys.exit()

	print(f"\nConnected to the {DATABASE} database.")
	try:
		choice = -1
		while choice != QUIT: 
			choice = get_user_choice(OPERATIONS)
			
			if choice == 0:
				choice = get_user_choice(INFO_PROCESSING_OPTIONS)
				if choice == 0:
					# store info
					choice = get_user_choice(EUDS_OPTIONS)
					if choice == 0:
						enter_store_info(conn)
					elif choice == 1:
						update_store_info(conn)
					elif choice == 2:
						delete_store_info(conn)
					elif choice == 3:
						search_store_info(conn)
				elif choice == 1:
					# member/customer info
					choice = get_user_choice(EUDS_OPTIONS_FOR_CUSTOMER_MEMBER)
					if choice == 0:
						create_customer(conn)
					elif choice == 1:
						enter_member_info(conn)
					elif choice == 2:
						update_member_info(conn)
					elif choice == 3:
						delete_customer_member_info(conn)
					elif choice == 4:
						search_customer_member_info(conn)
				elif choice == 2:
					#staff
					choice = get_user_choice(EUDS_OPTIONS)
					if choice == 0:
						enter_staff_info()
					elif choice == 1:
						update_staff_info()
					elif choice == 2:
						delete_staff_info()
					elif choice == 3:
						search_staff_info()
				
			elif choice == 1:
				choice = get_user_choice(INVENTORY_OPTIONS)
				if choice == 0:
					# products
					choice = get_user_choice(EUDS_OPTIONS)
					if choice == 0:
						enter_product_info()
					elif choice == 1:
						update_product_info()
					elif choice == 2:
						delete_product_info()
					elif choice == 3:
						search_product_info()
				elif choice == 1:
					# discounts
					choice = get_user_choice(EUDS_OPTIONS)
					if choice == 0:
						enter_discount_info()
					elif choice == 1:
						update_discount_info()
					elif choice == 2:
						delete_discount_info()
					elif choice == 3:
						search_discount_info()
				elif choice == 2:
					# inventory
					choice = get_user_choice(IRS_OPTIONS)
					if choice == 0:
						increase_inventory()
					elif choice == 1:
						remove_inventory()
					elif choice == 2:
						search_inventory()
					
			elif choice == 2:
				choice = get_user_choice(BILL_TRANSACT_OPTIONS)
				if choice == 0:
					gen_rewards_for_member()
				elif choice == 1:
					gen_rewards_for_employee()
				elif choice == 2:
					record_transaction()
			
			elif choice == 3:
				#still working on this
				pass

	finally:
		conn.close()
		print("Goodbye.")


##############
# CONNECTION #
##############

def create_connection():
	""" 
	Create a connection to the given database 
	Returns:
		conn: Connection object (or None if unsuccessful)
	"""
	username = "" #prompt_for_string("Username: ")
	password = "" #getpass("Password: ")

	try:
		conn = pymysql.connect(
			host=HOST,
			user=username,
			password=password,
			database=DATABASE,
		) # note that autocommit is False by default!
	except pymysql.MySQLError as e:
		print('Cannot connect to database:', e)
		conn = None

	return conn

##############
# OPERATIONS #
##############

def print_table(conn):
	"""
	Prints all contents of a selected table
	Params:
		conn: Connection object
	"""
	try:
		with conn.cursor() as cur:
			cur.execute("SHOW TABLES;")
			tables = cur.fetchall() #fetchone() can be done as well
			
			i = 0
			for row in tables:
				print(f"{i}. {row[0]}")
				i += 1
            
			# avoid sql injection
			table_num = prompt_for_int("Which table number? ")
			table_name = tables[table_num][0]
			sql_select_all = f"SELECT * FROM `{table_name}`;"
			cur.execute(sql_select_all)
			
			row = cur.fetchone()
			while row is not None:
				print(row)
				row = cur.fetchone()

	except pymysql.MySQLError as e:
		print("could not read table: ", e)
	pass

	
def add_employee(conn):
	""" 
	Handles all logic to add an employee to the database
	Params:
		conn: Connection object
	"""
	try:
		print("\nPlease enter the following information about the employee.")
		new_tuple = (
			prompt_for_int("Employee ID: "),
			prompt_for_string("Last name: "),
			prompt_for_string("First name: "),
			prompt_for_string("Title: "),
			prompt_for_int("Supervisor's Employee ID: "),
			prompt_for_string("Birth date: "),
			prompt_for_string("Hire date: "),
			prompt_for_string("Address: "),
			prompt_for_string("City: "),
			prompt_for_string("State: "),
			prompt_for_string("Country: "),
			prompt_for_string("Postal code: "),
			prompt_for_string("Phone: "),
			prompt_for_string("Fax: "),
			prompt_for_string("Email: ")
		)
		conn.begin()
		with conn.cursor() as cur:
			sql_insert_emp = """
				INSERT INTO Employee
				VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s);
				"""
			lines_affected = cur.execute(sql_insert_emp, new_tuple)
			if lines_affected != 1:
				raise ValueError("Adding one tuple to Employee did not affect one row...")
	except (pymysql.MySQLError, ValueError) as e:
		conn.rollback()
		print(f"\nCould not add employee (rolled back): {e}")
	else:
		conn.commit()
		print(f"\nEmployee added successfully.")



def add_album(conn):
	""" 
	Handles all logic to add a new album to the database,
	including its corresponding tracks
	Params:
		conn: Connection object
	"""
	pass

#####
# new stuff for the project
#####
	
def enter_staff_info():
	print("enter staff")
	
def update_staff_info():
	print("update staff")
	
def delete_staff_info():
	print("delete staff")
	
def search_staff_info():
	print("search staff")   
	
def enter_product_info():
	print("enter product")

def update_product_info():
	print("update product")
	
def delete_product_info():
	print("delete product")
	
def search_product_info():
	print("search product")
	
def enter_discount_info():
	print("enter discount")

def update_discount_info():
	print("update discount")
	
def delete_discount_info():
	print("delete discount")
	
def search_discount_info():
	print("search discount")
	
def increase_inventory():
	print("increase inventory")
	
def remove_inventory():
	print("remove inventory")
	
def search_inventory():
	print("search inventory")
	
def generate_reward_member():
	print("generate reward member")
	
def generate_reward_employee():
	print("generate reward employee")
	
def create_transaction():
	print("create transaction")
	


if __name__ == "__main__":
	main()

