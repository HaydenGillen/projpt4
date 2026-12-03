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
        print("\nSearch inventory by:")
        print("1. Product ID")
        print("2. Product Name")

        choice = prompt_for_int("Enter choice: ")
        storeid = prompt_for_int("Store ID: ")

        with conn.cursor() as cur:

            if choice == 1:
                productid = prompt_for_int("Product ID: ")

                sql = """
                    SELECT P.Name, M.QuantityInStock
                    FROM Merchandise M
                    JOIN ProductName P
                    ON M.ProductID = P.MerchProductID
                    WHERE M.StoreID = %s
                    AND M.ProductID = %s;
                """

                cur.execute(sql, (storeid, productid))

            elif choice == 2:
                product_name = prompt_for_string("Product Name: ")

                sql = """
                    SELECT P.Name, M.QuantityInStock
                    FROM Merchandise M
                    JOIN ProductName P
                    ON M.ProductID = P.MerchProductID
                    WHERE M.StoreID = %s
                    AND P.Name LIKE %s;
                """

                cur.execute(sql, (storeid, "%" + product_name + "%"))

            else:
                print("Invalid choice.")
                return

            results = cur.fetchall()

            if not results:
                print("No inventory found.")
            else:
                for row in results:
                    print("Product:", row[0])
                    print("Quantity in stock:", row[1])

    except pymysql.MySQLError as e:
        print("Could not search inventory:", e)