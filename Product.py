import sys
import pymysql
from getpass import getpass
from InputHelpers import *

def enter_product_info(conn):
	try:
		print("\nPlease enter the following information about the product.")
		store_id = prompt_for_int("Store ID: ")
		productname = prompt_for_string("Product Name: ")
		quantity = prompt_for_int("Quantity in Stock: ")
		buy_price = prompt_for_float("Buy Price: ")
		sell_price = prompt_for_float("Sell Price: ")

		conn.begin()
		with conn.cursor() as cur:
			sql_search_product = """
				SELECT MerchProductID 
				FROM ProductName
				WHERE Name=%s;
				"""
			cur.execute(sql_search_product, (productname,))
			result = cur.fetchone()

			if result is None:
				sql_insert_productname = """
					INSERT INTO ProductName (Name)
					VALUES (%s);
					"""
				cur.execute(sql_insert_productname, (productname,))
				product_id = cur.lastrowid
			else:
				product_id = result[0]

			new_tuple = (
				store_id,
				product_id,
				quantity,
				buy_price,
				sell_price
			)

			sql_insert_merchandise = """
				INSERT INTO Merchandise (StoreID, ProductID, QuantityInStock, BuyPrice, SellPrice)
				VALUES (%s, %s, %s, %s, %s);
				"""
			line_affected = cur.execute(sql_insert_merchandise, new_tuple)

			if line_affected != 1:
				raise ValueError(
					"Adding one tuple to Merchandise did not affect one row..."
				)

	except (pymysql.MySQLError, ValueError) as e:
		conn.rollback()
		print(f"\nCould not add product (rolled back): {e}")
	else:
		conn.commit()
		print("Product added successfully.")

def update_product_info(conn):
    try:
        print("\nPlease enter the following information about the product to update.")
        store_id = prompt_for_int("Store ID: ")
        product_id = prompt_for_int("Product ID: ")
        productname = prompt_for_string("Product Name: ")
        quantity = prompt_for_int("Quantity in Stock: ")
        buy_price = prompt_for_float("Buy Price: ")
        sell_price = prompt_for_float("Sell Price: ")

        conn.begin()
        with conn.cursor() as cur:
            sql_check_product = """
                SELECT ProductID
                FROM Merchandise
                WHERE StoreID=%s AND ProductID=%s;
                """
            cur.execute(sql_check_product, (store_id, product_id))
            result = cur.fetchone()

            if result is None:
                raise ValueError("Product not found in the specified store.")

            sql_update_name = """
                UPDATE ProductName
                SET Name=%s
                WHERE MerchProductID=%s;
                """
            cur.execute(sql_update_name, (productname, product_id))

            sql_update_product = """
                UPDATE Merchandise
                SET QuantityInStock=%s, BuyPrice=%s, SellPrice=%s
                WHERE StoreID=%s AND ProductID=%s;
                """

            new_tuple = (
                quantity,
                buy_price,
                sell_price,
                store_id,
                product_id
            )

            cur.execute(sql_update_product, new_tuple)

    except (pymysql.MySQLError, ValueError) as e:
        conn.rollback()
        print(f"\nCould not update product (rolled back): {e}")
    else:
        conn.commit()
        print("Product updated successfully.")

#Soft delete, setting the product as inactive instead of removing it from the database
def delete_product_info(conn):
	try:
		print("\nPlease enter the following information about the product to delete.")
		new_tuple = (
			prompt_for_int("Store ID: "),
			prompt_for_int("Product ID: ")
		)

		conn.begin()
		with conn.cursor() as cur:
			sql_delete_product = """
				UPDATE Merchandise
				SET isActive=0
				WHERE StoreID=%s AND ProductID=%s AND isActive=1;
				"""
			line_affected = cur.execute(sql_delete_product, new_tuple)

			if line_affected != 1:
				raise ValueError(
					"Deleting one tuple in Merchandise did not affect one row..."
				)

	except (pymysql.MySQLError, ValueError) as e:
		conn.rollback()
		print(f"\nCould not delete product (rolled back): {e}")
	else:
		conn.commit()
		print("Product deleted successfully.")
	
def search_product_info(conn):
	try:
		print("\nPlease enter the following information about the product to search.")
		new_tuple = (
			prompt_for_int("Store ID: "),
			prompt_for_int("Product ID: ")
		)

		with conn.cursor() as cur:
			sql_search_product = """
				SELECT * FROM Merchandise
				WHERE StoreID=%s AND ProductID=%s;
				"""
			cur.execute(sql_search_product, new_tuple)
			result = cur.fetchone()

			if result is None:
				print("No product found with that ID in the specified store.")
			else:
				print("Product found:", result)
	except pymysql.MySQLError as e:
		print(f"\nCould not search for product: {e}")