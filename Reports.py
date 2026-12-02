import sys
import pymysql
from getpass import getpass
from InputHelpers import *

def sale_by_day(conn):
	"""
	Prints total sales by day
	Params:
		conn: Connection object
	"""
	try:
		with conn.cursor() as cur:
			new_tuple = (
				prompt_for_string("Date (YYYY-MM-DD): "),
			)
			sql_insert_emp = """
				SELECT SUM(TotalPrice) FROM Transaction
				WHERE PurchaseDate = %s;
				"""
			
			cur.execute(sql_insert_emp, new_tuple)
			total = cur.fetchone()
			print("total:", total)

	except pymysql.MySQLError as e:
		print("could not read table: ", e)
    
def sale_by_month(conn):
	"""
	Prints total sales by month
	Params:
		conn: Connection object
	"""
	try:
		with conn.cursor() as cur:
			new_tuple = (
				prompt_for_string("Year (YYYY): "),
				prompt_for_string("Month (MM): "),
			)
			sql_insert_emp = """
				SELECT SUM(TotalPrice) FROM Transaction
				WHERE YEAR(PurchaseDate) = %s AND MONTH(PurchaseDate) = %s;
				"""
			
			cur.execute(sql_insert_emp, new_tuple)
			total = cur.fetchone()
			print("total:", total)

	except pymysql.MySQLError as e:
		print("could not read table: ", e)
    
def sale_by_year(conn):
	"""
	Prints total sales by year
	Params:
		conn: Connection object
	"""
	try:
		with conn.cursor() as cur:
			new_tuple = (
				prompt_for_string("Year (YYYY): "),
			)
			sql_insert_emp = """
				SELECT SUM(TotalPrice) FROM Transaction
				WHERE YEAR(PurchaseDate) = %s;
				"""
			
			cur.execute(sql_insert_emp, new_tuple)
			total = cur.fetchone()
			print("total:", total)

	except pymysql.MySQLError as e:
		print("could not read table: ", e)
	
def inventory_at_all_stores(conn):
	"""
	Prints inventory of an item at all stores
	Params:
		conn: Connection object
	"""
	try:
		with conn.cursor() as cur:
			new_tuple = (
				prompt_for_string("ProductID: "),
			)
			sql_insert_emp = """
				SELECT * FROM Merchandise
				WHERE ProductID = %s;
				"""
			cur.execute("DESCRIBE Merchandise")
			col_names = [row[0] for row in cur.fetchall()];
			print(col_names)
			
			cur.execute(sql_insert_emp, new_tuple)
			row = cur.fetchone()
			while row is not None:
				print(row)
				row = cur.fetchone()

	except pymysql.MySQLError as e:
		print("could not read table: ", e)

def all_inventory_at_store(conn):
	"""
	Prints all inventory at a store
	Params:
		conn: Connection object
	"""
	try:
		with conn.cursor() as cur:
			new_tuple = (
				prompt_for_string("StoreID: "),
			)
			sql_insert_emp = """
				SELECT * FROM Merchandise
				WHERE StoreID = %s;
				"""
			cur.execute("DESCRIBE Merchandise")
			col_names = [row[0] for row in cur.fetchall()];
			print(col_names)
			
			cur.execute(sql_insert_emp, new_tuple)
			row = cur.fetchone()
			while row is not None:
				print(row)
				row = cur.fetchone()

	except pymysql.MySQLError as e:
		print("could not read table: ", e)
	
def customer_purchases_total(conn):
	"""
	Prints total purchase price by a customer between specific dates
	Params:
		conn: Connection object
	"""
	try:
		with conn.cursor() as cur:
			new_tuple = (
				prompt_for_string("CustomerID: "),               
				prompt_for_string("Beginning Date: "),
				prompt_for_string("Ending Date: "),
			)
			sql_insert_emp = """
				SELECT BuysCustomerID, SUM(TotalPrice)
				FROM transaction 
				WHERE BuysCustomerID = %s
					AND PurchaseDate BETWEEN %s AND %s;
				"""
			
			cur.execute(sql_insert_emp, new_tuple)
			total = cur.fetchone()
			print("(CustomerID, total):", total)

	except pymysql.MySQLError as e:
		print("could not read table: ", e)
	