import pandas as pd
import datetime
import random
import globals

def add_new_customer(name, e_mail, phone, street, city, country):
    """Adds a new customer to the customer and address databases.

        Generates a unique customer ID, records creation date, and stores all
        customer information.

        Args:
            name (str): Full name of the customer
            e_mail (str): Customer's email address
            phone (str/int): Customer's phone number
            street (str): Street address
            city (str): City name
            country (str): Country name

        Writes to:
            - globals.customer_file: Appends customer details
            - globals.address_file: Appends address details
        """

    customer_id = register_new_customer()
    created = datetime.datetime.now().strftime('%Y-%m-%d')
    updated = created

    data = [[customer_id, name, e_mail, str(phone), created, updated]]
    df = pd.DataFrame(data, columns=['ID', 'NAME', 'EMAIL', 'PHONE', 'CREATED', 'UPDATED'])
    df.to_csv(globals.customer_file, mode='a', header=False, index=False)

    data = [[customer_id, street, city, country]]
    df = pd.DataFrame(data, columns=['ID', 'STREET', 'CITY', 'COUNTRY'])
    df.to_csv(globals.address_file, mode='a', header=False, index=False)

def update_customer(customer_id, name, email, phone, street, city, country):
    """Updates existing customer information in both customer and address databases.

        Args:
            customer_id (str/int): ID of customer to update
            name (str): Updated name
            email (str): Updated email
            phone (str/int): Updated phone
            street (str): Updated street
            city (str): Updated city
            country (str): Updated country

        Raises:
            FileNotFoundError: If either customer or address files don't exist

        Writes to:
            - globals.customer_file: Updates modified fields
            - globals.address_file: Updates modified address fields
        """

    try:
        customers = pd.read_csv(globals.customer_file, dtype={'PHONE': str})
        addresses = pd.read_csv(globals.address_file)
    except FileNotFoundError:
        print("CSV file not found")
        return

    match = customers['ID'].astype(str) == str(customer_id)

    if not match.any():
        print("ID not found")
        return

    matched_ids = customers.loc[match, 'ID']

    if name:
        customers.loc[match, 'NAME'] = name
    if email:
        customers.loc[match, 'EMAIL'] = email
    if phone:
        customers.loc[match, 'PHONE'] = str(phone)

    customers.loc[match, 'UPDATED'] = datetime.datetime.now().strftime('%Y-%m-%d')

    for customer_id in matched_ids:
        address_match = addresses['ID'] == customer_id
        if street:
            addresses.loc[address_match, 'STREET'] = street
        if city:
            addresses.loc[address_match, 'CITY'] = city
        if country:
            addresses.loc[address_match, 'COUNTRY'] = country

    customers.to_csv(globals.customer_file, index=False)
    addresses.to_csv(globals.address_file, index=False)

def delete_customer(customer_id):
    """Removes a customer and their address from the databases.

        Args:
            customer_id (str/int): ID of customer to delete

        Returns:
            None: If customer ID isn't found

        Writes to:
            - globals.customer_file: Removes customer record
            - globals.address_file: Removes associated address
        """

    customer_df = pd.read_csv(globals.customer_file)
    address_df = pd.read_csv(globals.address_file)

    if not (customer_df['ID'].astype(str) == str(customer_id)).any():
        print('No ID found')
        return
779
    customer_df = customer_df[customer_df['ID'].astype(str) != str(customer_id)]
    customer_df.to_csv(globals.customer_file, index=False)

    address_df = address_df[address_df['ID'].astype(str) != str(customer_id)]
    address_df.to_csv(globals.address_file, index=False)

def register_new_customer():
    """Generates a unique 3-digit customer ID not currently in use.

        Reads existing customer IDs to ensure no duplicates are generated.

        Returns:
            str: A unique 3-digit customer ID as string

        Raises:
            FileNotFoundError: If customer file doesn't exist
        """

    df = pd.read_csv(globals.customer_file)
    existing_ids = df['ID'].astype(str).str.strip()

    while True:
        new_id = str(random.randint(100, 999))
        if new_id not in existing_ids:
            return new_id