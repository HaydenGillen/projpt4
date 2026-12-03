import sys
import pymysql
from getpass import getpass
from InputHelpers import *

def sale_by_day(conn):
    try:
        date = prompt_for_string("Date (YYYY-MM-DD): ")

        with conn.cursor() as cur:
            sql = """
                SELECT COALESCE(SUM(TotalPrice), 0)
                FROM `Transaction`
                WHERE PurchaseDate = %s;
            """

            cur.execute(sql, (date,))
            total = cur.fetchone()[0]

            print("Total sales for", date, ":", total)

    except pymysql.MySQLError as e:
        print("Could not generate daily sales report:", e)

    
def sale_by_month(conn):
    try:
        month = prompt_for_string("Month (YYYY-MM): ")

        with conn.cursor() as cur:
            sql = """
                SELECT COALESCE(SUM(TotalPrice), 0)
                FROM `Transaction`
                WHERE DATE_FORMAT(PurchaseDate, '%Y-%m') = %s;
            """

            cur.execute(sql, (month,))
            total = cur.fetchone()[0]

            print("Total sales for", month, ":", total)

    except pymysql.MySQLError as e:
        print("Could not generate monthly sales report:", e)
    
def sale_by_year(conn):
    try:
        year = prompt_for_int("Year (YYYY): ")

        with conn.cursor() as cur:
            sql = """
                SELECT COALESCE(SUM(TotalPrice), 0)
                FROM `Transaction`
                WHERE YEAR(PurchaseDate) = %s;
            """

            cur.execute(sql, (year,))
            total = cur.fetchone()[0]

            print("Total sales for", year, ":", total)

    except pymysql.MySQLError as e:
        print("Could not generate yearly sales report:", e)

	

def inventory_at_all_stores(conn):
    try:
        product_id = prompt_for_int("Product ID: ")

        with conn.cursor() as cur:
            sql = """
                SELECT
                    M.StoreID,
                    M.ProductID,
                    P.Name,
                    M.QuantityInStock
                FROM Merchandise M
                JOIN ProductName P
                    ON M.ProductID = P.MerchProductID
                WHERE M.ProductID = %s;
            """

            cur.execute(sql, (product_id,))
            results = cur.fetchall()

            if not results:
                print("No inventory found for this product.")
            else:
                print("\nProduct Inventory at All Stores")

                for row in results:
                    print("-----------------------------")
                    print("Store ID:", row[0])
                    print("Product ID:", row[1])
                    print("Product Name:", row[2])
                    print("Quantity:", row[3])

    except pymysql.MySQLError as e:
        print("Could not generate product inventory report:", e)

def all_inventory_at_store(conn):
    try:
        store_id = prompt_for_int("Store ID: ")

        with conn.cursor() as cur:
            sql = """
                SELECT
                    M.StoreID,
                    M.ProductID,
                    P.Name,
                    M.QuantityInStock
                FROM Merchandise M
                JOIN ProductName P
                    ON M.ProductID = P.MerchProductID
                WHERE M.StoreID = %s;
            """

            cur.execute(sql, (store_id,))
            results = cur.fetchall()

            if not results:
                print("No inventory found for this store.")
            else:
                print("\nInventory at Store", store_id)

                for row in results:
                    print("-----------------------------")
                    print("Store ID:", row[0])
                    print("Product ID:", row[1])
                    print("Product Name:", row[2])
                    print("Quantity:", row[3])

    except pymysql.MySQLError as e:
        print("Could not generate store inventory report:", e)
	
def customer_purchases_total(conn):
    try:
        customer_id = prompt_for_int("Customer ID: ")
        begin_date = prompt_for_string("Beginning Date (YYYY-MM-DD): ")
        end_date = prompt_for_string("Ending Date (YYYY-MM-DD): ")

        with conn.cursor() as cur:
            sql = """
                SELECT
                    BuysCustomerID,
                    COALESCE(SUM(TotalPrice), 0)
                FROM `Transaction`
                WHERE BuysCustomerID = %s
                AND PurchaseDate BETWEEN %s AND %s
                GROUP BY BuysCustomerID;
            """

            cur.execute(sql, (customer_id, begin_date, end_date))
            result = cur.fetchone()

            if result is None:
                print("No purchases found for this customer during that time.")
            else:
                print("Customer ID:", result[0])
                print("Total purchases: $", result[1])

    except pymysql.MySQLError as e:
        print("Could not generate customer purchase report:", e)
	