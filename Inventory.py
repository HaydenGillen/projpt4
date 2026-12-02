import sys
import pymysql
from getpass import getpass
from InputHelpers import *


def increase_inventory(conn):
    try:
        print("\nPlease enter the following information about the inventory to increase.")
        storeid = prompt_for_int("Store ID: ")
        productid = prompt_for_int("Product ID: ")
        quantity_to_add = prompt_for_int("Number of items to add: ")

        if quantity_to_add <= 0:
            raise ValueError("Quantity to add must be a positive integer.")

        conn.begin()
        with conn.cursor() as cur:
            sql_increase_inventory = """
				UPDATE Merchandise
				SET QuantityInStock=QuantityInStock + %s
				WHERE StoreID=%s AND ProductID=%s;
				"""
            line_affected = cur.execute(sql_increase_inventory, (quantity_to_add, storeid, productid))

            if line_affected != 1:
                raise ValueError(
                    "Increasing inventory did not affect one row..."
                )
        conn.commit()
        print("Inventory increased successfully.")

    except (pymysql.MySQLError, ValueError) as e:
        conn.rollback()
        print(f"\nCould not increase inventory (rolled back): {e}")


def remove_inventory(conn):
    try:
        print("\nPlease enter the following information about the inventory to remove.")
        storeid = prompt_for_int("Store ID: ")
        productid = prompt_for_int("Product ID: ")
        quantity_to_remove = prompt_for_int("Number of items to remove: ")

        if quantity_to_remove <= 0:
            raise ValueError("Quantity to remove must be a positive integer.")

        conn.begin()
        with conn.cursor() as cur:
            sql_remove_inventory = """
				UPDATE Merchandise
				SET QuantityInStock=QuantityInStock - %s
				WHERE StoreID=%s AND ProductID=%s AND QuantityInStock >= %s;
				"""
            line_affected = cur.execute(sql_remove_inventory,
                                        (quantity_to_remove, storeid, productid, quantity_to_remove))

            if line_affected != 1:
                raise ValueError(
                    "Removing inventory did not affect one row or insufficient stock..."
                )
        conn.commit()
        print("Inventory removed successfully.")

    except (pymysql.MySQLError, ValueError) as e:
        conn.rollback()
        print(f"\nCould not remove inventory (rolled back): {e}")
	
def search_inventory(conn):
	try:
		print("\nPlease enter the following information about the inventory to search.")
		storeid = prompt_for_int("Store ID: ")
		productid = prompt_for_int("Product ID: ")

		with conn.cursor() as cur:
			sql_search_inventory = """
				SELECT QuantityInStock FROM Merchandise
				WHERE StoreID=%s AND ProductID=%s;
				"""
			cur.execute(sql_search_inventory, (storeid, productid))
			result = cur.fetchone()

			if result is None:
				print("No inventory found for that product in the specified store.")
			else:
				print(f"Inventory found: {result[0]} items in stock.")
	except pymysql.MySQLError as e:
		print(f"\nCould not search for inventory: {e}")