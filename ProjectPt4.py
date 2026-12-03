import sys
import pymysql
from getpass import getpass
from StoreOperations import *
from CustomerMember import *
from Staff import *
from Product import *
from Discount import *
from Inventory import *
from Transaction import *
from Reports import *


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

REPORTS_OPTIONS = {
	0: "Total sales by day",
	1: "Total sales by month",
	2: "Total sales by year",
	3: "inventory of X at every store",
	4: "inventory of every product at store X",
	5: "Customer purchase amount for a given time period",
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
						enter_staff_info(conn)
					elif choice == 1:
						update_staff_info(conn)
					elif choice == 2:
						delete_staff_info(conn)
					elif choice == 3:
						search_staff_info(conn)
				
			elif choice == 1:
				choice = get_user_choice(INVENTORY_OPTIONS)
				if choice == 0:
					# products
					choice = get_user_choice(EUDS_OPTIONS)
					if choice == 0:
						enter_product_info(conn)
					elif choice == 1:
						update_product_info(conn)
					elif choice == 2:
						delete_product_info(conn)
					elif choice == 3:
						search_product_info(conn)
				elif choice == 1:
					# discounts
					choice = get_user_choice(EUDS_OPTIONS)
					if choice == 0:
						enter_discount_info(conn)
					elif choice == 1:
						update_discount_info(conn)
					elif choice == 2:
						delete_discount_info(conn)
					elif choice == 3:
						search_discount_info(conn)
				elif choice == 2:
					# inventory
					choice = get_user_choice(IRS_OPTIONS)
					if choice == 0:
						increase_inventory(conn)
					elif choice == 1:
						remove_inventory(conn)
					elif choice == 2:
						search_inventory(conn)
					
			elif choice == 2:
				choice = get_user_choice(BILL_TRANSACT_OPTIONS)
				# billing and transaction options
				if choice == 0:
					generate_reward_member(conn)
				elif choice == 1:
					generate_reward_employee(conn)
				elif choice == 2:
					make_transaction(conn)
			
			elif choice == 3:
				choice = get_user_choice(REPORTS_OPTIONS)
				# reports
				if choice == 0:
					sale_by_day(conn)
				elif choice == 1:
					sale_by_month(conn)
				elif choice == 2:
					sale_by_year(conn)
				elif choice == 3:
					inventory_at_all_stores(conn)
				elif choice == 4:
					all_inventory_at_store(conn)
				elif choice == 5:
					customer_purchases_total(conn)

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
	username = "root" #prompt_for_string("Username: ")
	password = "D0gCat1Grilli0n33" #getpass("Password: ")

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


if __name__ == "__main__":
	main()

