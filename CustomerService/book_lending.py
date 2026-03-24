import pandas as pd
import os
import datetime
import globals

def check_customer_exists(customer_id):
    """Checks if a customer exists in the customer database.

       Args:
           customer_id (str/int): Customer ID to check

       Returns:
           bool: True if customer exists, False otherwise

       Raises:
           FileNotFoundError: If customer file doesn't exist
           Exception: For other unexpected errors
       """

    try:
        df = pd.read_csv(globals.customer_file)
        return str(customer_id) in df['ID'].astype(str).values
    except FileNotFoundError:
        print("No customer CSV file found")
        return False
    except Exception as e:
        print(f"Error: {e}")
        return False

def check_book_exists(book_id):
    """Checks if a book exists in the book database.

        Args:
            book_id (str/int): Book ID to check

        Returns:
            bool: True if book exists, False otherwise

        Raises:
            FileNotFoundError: If book file doesn't exist
            Exception: For other unexpected errors (logged to console)
        """

    try:
        df = pd.read_csv(globals.book_file)
        return str(book_id) in df['ID'].astype(str).values
    except FileNotFoundError:
        print("No book CSV file found")
        return False
    except Exception as e:
        print(f"Error: {e}")
        return False

def book_renting(customer_id, book_ids_str):
    """Records the rental of one or more books by a customer.

        Creates or updates a customer-specific rental record file with:
        - Book IDs
        - Rental date (current date)
        - Returned status (initially '-')

        Args:
            customer_id (str/int): ID of renting customer
            book_ids_str (str): Comma-separated string of book IDs

        Returns:
            None: If customer doesn't exist or no valid books provided

        Writes to:
            DATABASE/{customer_id}.csv: Creates/updates rental records
        """

    if not check_customer_exists(customer_id):
        print('No customer ID found')
        return

    book_ids = [book_id.strip() for book_id in book_ids_str.split(',') if book_id.strip()]

    valid_books = []

    for book_id in book_ids:
        if check_book_exists(book_id):
            rented = datetime.datetime.now().strftime('%Y-%m-%d')
            returned = '-'
            valid_books.append([book_id, rented, returned])
        else:
            print(f"No book ID found: {book_id}")

    if not valid_books:
        print("No valid books to rent.")
        return

    df = pd.DataFrame(valid_books, columns=['ID', 'RENTED', 'RETURNED'])

    df.to_csv(f"DATABASE/{customer_id}.csv", mode="a", header=not os.path.exists(f"DATABASE/{customer_id}.csv"), index=False)

def book_returning(customer_id, book_ids_str):
    """Records the return of one or more rented books.

        Updates the customer's rental record file by setting return date
        for specified books that were previously rented and not returned.

        Args:
            customer_id (str/int): ID of returning customer
            book_ids_str (str): Comma-separated string of book IDs

        Returns:
            None: If no rental record exists or no books to return

        Writes to:
            DATABASE/{customer_id}.csv: Updates return dates
        """

    if not os.path.exists(f"DATABASE/{customer_id}.csv"):
        print("No rental record found for this customer.")
        return

    try:
        df = pd.read_csv(f"DATABASE/{customer_id}.csv")
    except Exception as e:
        print(f"Error: {e}")
        return

    book_ids = [book_id.strip() for book_id in book_ids_str.split(',') if book_id.strip()]

    updated = False
    for book_id in book_ids:
        match = (df['ID'].astype(str) == book_id) & (df['RETURNED'] == '-')
        if match.any():
            df.loc[match, 'RETURNED'] = datetime.datetime.now().strftime('%Y-%m-%d')
            updated = True
        else:
            print(f"Book {book_id} is not currently rented.")

    if updated:
        df.to_csv(f"DATABASE/{customer_id}.csv", index=False)