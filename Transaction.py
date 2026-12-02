import sys
import pymysql
from getpass import getpass
from InputHelpers import *

def generate_reward_member(conn):
	try:
		with conn.cursor() as cur:
			sql_generate_reward_member = """
				SELECT M.CustomerID, M.Email,
					SUM(T.TotalAmount) AS MonthlyPurchases,
					ROUND(SUM(T.TotalPrice)* 0.02, 2) AS Reward Points
				FROM Member M
				JOIN `Transaction` T
					ON M.CustomerID = T.BuysCustomerID
				WHERE MONTH(T.PurchaseDate) = MONTH(CURRENT_DATE())
					AND YEAR(T.PurchaseDate) = YEAR(CURRENT_DATE())
				GROUP BY M.CustomerID, M.Email;
				"""
			cur.execute(sql_generate_reward_member)
			results = cur.fetchall()

			if not results:
				print("No rewards to generate for members this month.")
				return

			for row in results:
				customer_id, email, monthly_purchases, reward_points = row

				print("\n--------------------------------")
				print(f"To: {email}")
				print(f"Subject: MuskieCo Monthly Reward Points")
				print()
				print(f"Dear Customer #{customer_id},")
				print(f"Thank you for shopping at MuskieCo!")
				print(f"This month, you have made purchases totaling ${monthly_purchases:.2f}.")
				print(f"You have earned {reward_points:.2f} reward points.")
				print("We appreciate your loyalty and look forward to serving you again!")
				print("--------------------------------\n")

	except pymysql.MySQLError as e:
		print(f"\nCould not generate rewards for members: {e}")
	
def generate_reward_employee(conn):
	try:
		with conn.cursor() as cur:
			sql_generate_reward_employee = """
				SELECT S.StaffID, S.Name,
					COUNT(M.CustomerID) AS TotalSignUps,
					COUNT(M.CustomerID) * 25 as RewardAmount
				FROM Staff S
				JOIN Member M
					ON S.StaffID = M.AssistsStaffID
				WHERE QUARTER(M.SignUpDate) = QUARTER(CURRENT_DATE())
					AND YEAR(M.SignUpDate) = YEAR(CURRENT_DATE())
				GROUP BY S.StaffID, S.Name;
				"""
			cur.execute(sql_generate_reward_employee)
			results = cur.fetchall()

			if not results:
				print("No rewards to generate for employees this quarter.")
				return

			for row in results:
				staff_id, name, total_signups, reward_amount = row

				print("\n--------------------------------")
				print(f"To: {name} (Staff ID: {staff_id})")
				print(f"Subject: MuskieCo Quarterly Reward Checks")
				print()
				print(f"Dear {name},")
				print(f"This quarter, you have assisted {total_signups} new member sign-ups.")
				print(f"You have earned a reward of ${reward_amount:.2f}.")
				print("Thank you for your hard work and dedication!")
				print("--------------------------------\n")
	except pymysql.MySQLError as e:
		print(f"\nCould not generate rewards for employees: {e}")
	
def make_transaction(conn):
    try:
        print("\nPlease enter the transaction information.")

        purchase_date = prompt_for_string("Purchase Date (YYYY-MM-DD): ")
        store_id = prompt_for_int("Store ID: ")
        customer_id = prompt_for_int("Customer ID: ")
        staff_id = prompt_for_int("Staff ID: ")
        number_of_items = prompt_for_int("Number of different products: ")

        if number_of_items <= 0:
            raise ValueError("Transaction must contain at least one product.")

        total_price = 0

        conn.begin()

        with conn.cursor() as cur:
            sql_insert_transaction = """
                INSERT INTO `Transaction`
                (PurchaseDate, TotalPrice, OccuredAtStoreID,
                 BuysCustomerID, RangUpStaffID)
                VALUES (%s, %s, %s, %s, %s);
                """

            cur.execute(sql_insert_transaction, (
                purchase_date,
                0,
                store_id,
                customer_id,
                staff_id
            ))

            transaction_id = cur.lastrowid

            for i in range(number_of_items):

                print(f"\nProduct {i + 1}")

                product_id = prompt_for_int("Product ID: ")
                quantity = prompt_for_int("Quantity: ")

                if quantity <= 0:
                    raise ValueError("Quantity must be greater than zero.")

                sql_search_product = """
                    SELECT P.Name, M.QuantityInStock,
                           M.SellPrice, D.DiscountPrice
                    FROM Merchandise M
                    JOIN ProductName P
                        ON M.ProductID = P.MerchProductID
                    LEFT JOIN Discount D
                        ON M.StoreID = D.StoreID
                        AND M.ProductID = D.ProductID
                    WHERE M.StoreID=%s AND M.ProductID=%s
                        AND M.isActive=1
                    FOR UPDATE;
                    """

                cur.execute(sql_search_product, (store_id, product_id))
                result = cur.fetchone()

                if result is None:
                    raise ValueError("Product not found or inactive.")

                product_name, stock, sell_price, discount_price = result

                if stock is None or stock < quantity:
                    raise ValueError(
                        f"Not enough inventory for {product_name}."
                    )

                if discount_price is not None:
                    item_price = discount_price
                    print(f"{product_name} is on sale!")
                else:
                    item_price = sell_price

                if item_price is None:
                    raise ValueError("Product does not have a valid price.")

                subtotal = item_price * quantity
                total_price += subtotal

                print(f"Product: {product_name}")
                print(f"Price per item: ${item_price:.2f}")
                print(f"Subtotal: ${subtotal:.2f}")

                # Record the purchased item
                sql_insert_item = """
                    INSERT INTO ItemQuantity
                    (TransactionID, StoreID, MerchProductID, Quantity)
                    VALUES (%s, %s, %s, %s);
                    """

                cur.execute(sql_insert_item, (
                    transaction_id,
                    store_id,
                    product_id,
                    quantity
                ))

                sql_update_inventory = """
                    UPDATE Merchandise
                    SET QuantityInStock = QuantityInStock - %s
                    WHERE StoreID=%s AND ProductID=%s;
                    """

                cur.execute(sql_update_inventory, (
                    quantity,
                    store_id,
                    product_id
                ))

            sql_update_transaction = """
                UPDATE `Transaction`
                SET TotalPrice=%s
                WHERE TransactionID=%s;
                """

            cur.execute(sql_update_transaction, (
                total_price,
                transaction_id
            ))

        conn.commit()

        print("\nTransaction completed successfully.")
        print(f"Transaction ID: {transaction_id}")
        print(f"Total Price: ${total_price:.2f}")

    except (pymysql.MySQLError, ValueError) as e:
        conn.rollback()
        print(f"\nCould not complete transaction (rolled back): {e}")