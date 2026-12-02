import sys
import pymysql
from getpass import getpass
from InputHelpers import *

def enter_discount_info(conn):
	try:
		print("\nPlease enter the following information about the discount.")
		new_tuple = (
			prompt_for_int("Store ID: "),
			prompt_for_int("Product ID: "),
			prompt_for_float("Discount Price: ")
		)

		conn.begin()
		with conn.cursor() as cur:
			sql_insert_discount = """
				INSERT INTO Discount (StoreID, ProductID, DiscountPrice)
				VALUES (%s, %s, %s);
				"""
			line_affected = cur.execute(sql_insert_discount, new_tuple)

			if line_affected != 1:
				raise ValueError(
					"Adding one tuple to Discount did not affect one row..."
				)
		conn.commit()
		print("Discount added successfully.")

	except (pymysql.MySQLError, ValueError) as e:
		conn.rollback()
		print(f"\nCould not add discount (rolled back): {e}")

def update_discount_info(conn):
	try:
		print("\nPlease enter the following information about the discount to update.")
		storeid = prompt_for_int("Store ID: "),
		productid = prompt_for_int("Product ID: "),
		discountprice = prompt_for_float("New Discount Price: ")

		conn.begin()
		with conn.cursor() as cur:
			sql_update_discount = """
				UPDATE Discount
				SET DiscountPrice=%s
				WHERE StoreID=%s AND ProductID=%s;
				"""
			line_affected = cur.execute(sql_update_discount, (discountprice, storeid, productid))

			if line_affected != 1:
				raise ValueError(
					"Updating one tuple in Discount did not affect one row..."
				)
		conn.commit()
		print("Discount updated successfully.")

	except (pymysql.MySQLError, ValueError) as e:
		conn.rollback()
		print(f"\nCould not update discount (rolled back): {e}")
	
def delete_discount_info(conn):
	try:
		print("\nPlease enter the following information about the discount to delete.")
		new_tuple = (
			prompt_for_int("Store ID: "),
			prompt_for_int("Product ID: ")
		)

		conn.begin()
		with conn.cursor() as cur:
			sql_delete_discount = """
				DELETE FROM Discount
				WHERE StoreID=%s AND ProductID=%s;
				"""
			line_affected = cur.execute(sql_delete_discount, new_tuple)

			if line_affected != 1:
				raise ValueError(
					"Deleting one tuple in Discount did not affect one row..."
				)
		conn.commit()
		print("Discount deleted successfully.")
	except (pymysql.MySQLError, ValueError) as e:
		conn.rollback()
		print(f"\nCould not delete discount (rolled back): {e}")
	
def search_discount_info(conn):
	try:
		print("\nPlease enter the following information about the discount to search.")
		new_tuple = (
			prompt_for_int("Store ID: "),
			prompt_for_int("Product ID: ")
		)

		with conn.cursor() as cur:
			sql_search_discount = """
				SELECT * FROM Discount
				WHERE StoreID=%s AND ProductID=%s;
				"""
			cur.execute(sql_search_discount, new_tuple)
			result = cur.fetchone()

			if result is None:
				print("No discount found for that product in the specified store.")
			else:
				print("Discount found:", result)
	except pymysql.MySQLError as e:
		print(f"\nCould not search for discount: {e}")