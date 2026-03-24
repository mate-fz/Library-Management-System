from tkinter import *
import tkinter as tk
import pandas as pd
import globals
import CustomerService.customer_service as cs
import CustomerService.book_handling as bh
import CustomerService.book_lending as bl

def show_customer_information_on_frame(frame):
    """Displays customer information form and list in a tkinter frame.

        Creates a form with entry fields for customer details and shows existing customers
        in a scrollable listbox above the form.

        Args:
            frame (tk.Frame): The parent frame to display the widgets in

        Returns:
            tuple: Contains:
                - form_frame (tk.Frame): The frame containing form elements
                - name_entry (tk.Entry): Entry widget for customer name
                - email_entry (tk.Entry): Entry widget for customer email
                - phone_entry (tk.Entry): Entry widget for customer phone
                - street_entry (tk.Entry): Entry widget for street address
                - city_entry (tk.Entry): Entry widget for city
                - country_entry (tk.Entry): Entry widget for country

        Note:
            Also calls show_customers() to display existing customer list
        """

    show_customers(frame)

    form_frame = Frame(frame)
    form_frame.place(relx=0.5, rely=0.7, anchor=CENTER)

    Label(form_frame, text='Name:').grid(row=0, column=0, sticky="e", pady=5, padx=5)
    name_entry = Entry(form_frame)
    name_entry.grid(row=0, column=1, sticky="w", pady=5, padx=5)

    Label(form_frame, text='E-mail:').grid(row=1, column=0, sticky="e", pady=5, padx=5)
    email_entry = Entry(form_frame)
    email_entry.grid(row=1, column=1, sticky="w", pady=5, padx=5)

    Label(form_frame, text='Phone:').grid(row=2, column=0, sticky="e", pady=5, padx=5)
    phone_entry = Entry(form_frame)
    phone_entry.grid(row=2, column=1, sticky="w", pady=5, padx=5)

    Label(form_frame, text='Street:').grid(row=3, column=0, sticky="e", pady=5, padx=5)
    street_entry = Entry(form_frame)
    street_entry.grid(row=3, column=1, sticky="w", pady=5, padx=5)

    Label(form_frame, text='City:').grid(row=4, column=0, sticky="e", pady=5, padx=5)
    city_entry = Entry(form_frame)
    city_entry.grid(row=4, column=1, sticky="w", pady=5, padx=5)

    Label(form_frame, text='Country:').grid(row=5, column=0, sticky="e", pady=5, padx=5)
    country_entry = Entry(form_frame)
    country_entry.grid(row=5, column=1, sticky="w", pady=5, padx=5)

    return form_frame, name_entry, email_entry, phone_entry, street_entry, city_entry, country_entry

def show_book_information_on_frame(frame):
    """Displays book information form and list in a tkinter frame.

        Creates a form with entry fields for book details and shows existing books
        in a scrollable listbox above the form.

        Args:
            frame (tk.Frame): The parent frame to display the widgets in

        Returns:
            tuple: Contains:
                - form_frame (tk.Frame): The frame containing form elements
                - author_entry (tk.Entry): Entry widget for book author
                - title_entry (tk.Entry): Entry widget for book title

        Note:
            Also calls show_books() to display existing book list
        """

    show_books(frame)

    form_frame = Frame(frame)
    form_frame.place(relx=0.5, rely=0.7, anchor=CENTER)

    Label(form_frame, text='Author:').grid(row=0, column=0, sticky="e", pady=5, padx=5)
    author_entry = Entry(form_frame)
    author_entry.grid(row=0, column=1, sticky="w", pady=5, padx=5)

    Label(form_frame, text='Title:').grid(row=1, column=0, sticky="e", pady=5, padx=5)
    title_entry = Entry(form_frame)
    title_entry.grid(row=1, column=1, sticky="w", pady=5, padx=5)

    return form_frame, author_entry, title_entry

def show_customers(frame):
    """Displays a list of customers in a scrollable listbox.

        Reads customer data from CSV files and displays it in a listbox
        with vertical scrollbar. Handles file not found errors gracefully.

        Args:
            frame (tk.Frame): The parent frame to display the list in

        Note:
            Merges customer data with address data using the ID field
            Formats phone numbers as strings to preserve formatting
        """

    scrollbar = tk.Scrollbar(frame)
    listbox = tk.Listbox(frame, height=10, width=80, yscrollcommand=scrollbar.set)

    listbox.place(relx=0.5, rely=0.35, anchor=CENTER)
    scrollbar.place(relx=0.95, rely=0.3, anchor=N)

    scrollbar.config(command=listbox.yview)

    try:
        customers = pd.read_csv(globals.customer_file, dtype={'PHONE': str})
        addresses = pd.read_csv(globals.address_file)

        df = pd.merge(customers, addresses, how='left', on='ID')

        for _, row in df.iterrows():
            listbox.insert(tk.END, f"{row['ID']} - {row['NAME']} - {row['EMAIL']} - {str(row['PHONE'])} - {row['STREET']} - {row['CITY']} - {row['COUNTRY']} - {row['CREATED']} - {row['UPDATED']}\n")
    except FileNotFoundError:
        listbox.insert(tk.END, f"{globals.customer_file} or {globals.address_file} not found.")

def show_books(frame):
    """Displays a list of books in a scrollable listbox.

        Reads book data from CSV file and displays it in a listbox
        with vertical scrollbar. Handles file not found errors gracefully.

        Args:
            frame (tk.Frame): The parent frame to display the list in
        """

    scrollbar = tk.Scrollbar(frame)
    listbox = tk.Listbox(frame, height=10, width=80, yscrollcommand=scrollbar.set)

    listbox.place(relx=0.5, rely=0.35, anchor=CENTER)
    scrollbar.place(relx=0.95, rely=0.3, anchor=N)

    scrollbar.config(command=listbox.yview)

    try:
        df = pd.read_csv(globals.book_file)

        for _, row in df.iterrows():
            listbox.insert(tk.END, f"{row['ID']} - {row['AUTHOR']} - {row['TITLE']} - {row['CREATED']} - {row['UPDATED']}\n")
    except FileNotFoundError:
        listbox.insert(tk.END, f"{globals.book_file} not found.")

def clear_frame(frame):
    """Removes all widgets from a tkinter frame.

        Args:
            frame (tk.Frame): The frame to clear of all child widgets
        """

    for widget in frame.winfo_children():
        widget.destroy()

def create_add_customer_frame(frame):
    """Creates and displays a customer addition form in the given frame.

        This function sets up a complete GUI form for adding customer records,
        including all customer information fields. The interface includes:
        - A title label
        - A form with entry fields for all customer details
        - Back and Submit buttons

        Args:
            frame (tk.Frame): The parent frame where the update interface will be placed.
                             This frame will be cleared before creating new widgets.
        """

    clear_frame(frame)

    Label(frame, text='ADD NEW CUSTOMER', font=('Arial', 20, 'bold')).place(relx=0.5, rely=0.1, anchor=CENTER)

    (form_frame, name_entry, email_entry, phone_entry, street_entry, city_entry, country_entry) = show_customer_information_on_frame(frame)

    def back_button():
        show_frame(globals.all_frames[0])

    def submit_button():
        name = name_entry.get()
        email = email_entry.get()
        phone = phone_entry.get()
        street = street_entry.get()
        city = city_entry.get()
        country = country_entry.get()

        cs.add_new_customer(name, email, phone, street, city, country)

        create_add_customer_frame(frame)

    Button(form_frame, text='Back', command=back_button).grid(row=6, column=0, sticky='w', pady=5, padx=5)
    Button(form_frame, text='Submit', command=submit_button, bg='green', fg='white').grid(row=6, column=1, sticky='e', pady=5, padx=5)

def create_update_customer_frame(frame):
    """Creates and displays the customer update interface within a tkinter frame.

        This function sets up a complete GUI form for updating existing customer records,
        including all customer information fields and an ID field to specify which customer
        to update. The interface includes:
        - A title label
        - A form with entry fields for all customer details
        - A customer ID field to identify which record to update
        - Back and Submit buttons

        Args:
            frame (tk.Frame): The parent frame where the update interface will be placed.
                             This frame will be cleared before creating new widgets.
        """

    clear_frame(frame)

    Label(frame, text='UPDATE CUSTOMER', font=('Arial', 20, 'bold')).place(relx=0.5, rely=0.1, anchor=CENTER)

    (form_frame, name_entry, email_entry, phone_entry, street_entry, city_entry, country_entry) = show_customer_information_on_frame(frame)

    Label(form_frame, text='ID:').grid(row=6, column=0, sticky="e", pady=5, padx=5)
    customer_id_entry = Entry(form_frame)
    customer_id_entry.grid(row=6, column=1, sticky="w", pady=5, padx=5)

    def back_button():
        show_frame(globals.all_frames[0])
    def submit_button():
        customer_id = customer_id_entry.get()
        name = name_entry.get()
        email = email_entry.get()
        phone = phone_entry.get()
        street = street_entry.get()
        city = city_entry.get()
        country = country_entry.get()

        cs.update_customer(customer_id, name, email, str(phone), street, city, country)

        create_update_customer_frame(frame)

    Button(form_frame, text='Back', command=back_button).grid(row=7, column=0, sticky='w', pady=5, padx=5)
    Button(form_frame, text='Submit', command=submit_button, bg='green', fg='white').grid(row=7, column=1, sticky='e', pady=5, padx=5)

def create_delete_customer_frame(frame):
    """Creates and displays the customer deletion interface within a tkinter frame.

        This function sets up a complete GUI form for deleting existing customer records,
        including all customer information fields and an ID field to specify which customer
        to delete. The interface includes:
        - A title label
        - A form with entry fields for all customer details
        - A customer ID field to identify which record to delete
        - Back and Submit buttons

        Args:
            frame (tk.Frame): The parent frame where the update interface will be placed.
                             This frame will be cleared before creating new widgets.
        """

    clear_frame(frame)

    Label(frame, text='DELETE CUSTOMER', font=('Arial', 20, 'bold')).place(relx=0.5, rely=0.1, anchor=CENTER)

    show_customers(frame)

    form_frame = Frame(frame)
    form_frame.place(relx=0.5, rely=0.7, anchor=CENTER)

    Label(form_frame, text='ID:').grid(row=0, column=0, sticky="e", pady=5, padx=5)
    customer_id_entry = Entry(form_frame)
    customer_id_entry.grid(row=0, column=1, sticky="w", pady=5, padx=5)

    def back_button():
        show_frame(globals.all_frames[0])
    def submit_button():
        customer_id = customer_id_entry.get()

        cs.delete_customer(customer_id)

        create_delete_customer_frame(frame)

    Button(form_frame, text='Back', command=back_button).grid(row=1, column=0, sticky='w', pady=5, padx=5)
    Button(form_frame, text='Submit', command=submit_button, bg='green', fg='white').grid(row=1, column=1, sticky='e', pady=5, padx=5)

def create_add_new_book_frame(frame):
    """Creates and displays the book addition interface within a tkinter frame.

        This function sets up a complete GUI form for adding new book records,
        including all existing book information. The interface includes:
        - A title label
        - A form with entry fields for all book details
        - Back and Submit buttons

        Args:
            frame (tk.Frame): The parent frame where the update interface will be placed.
                             This frame will be cleared before creating new widgets.
        """

    clear_frame(frame)

    Label(frame, text='ADD NEW BOOK', font=('Arial', 20, 'bold')).place(relx=0.5, rely=0.1, anchor=CENTER)

    (form_frame, author_entry, title_entry) = show_book_information_on_frame(frame)

    def back_button():
        show_frame(globals.all_frames[0])

    def submit_button():
        author = author_entry.get()
        title = title_entry.get()

        bh.add_new_book(author, title)

        create_add_new_book_frame(frame)

    Button(form_frame, text='Back', command=back_button).grid(row=3, column=0, sticky='w', pady=5, padx=5)
    Button(form_frame, text='Submit', command=submit_button, bg='green', fg='white').grid(row=3, column=1, sticky='e', pady=5, padx=5)

def create_update_book_frame(frame):
    """Creates and displays the book update interface within a tkinter frame.

        This function sets up a complete GUI form for updating book records,
        including all existing book information. The interface includes:
        - A title label
        - A form with entry fields for all book details
        - A book ID field to identify which record to update
        - Back and Submit buttons

        Args:
            frame (tk.Frame): The parent frame where the update interface will be placed.
                             This frame will be cleared before creating new widgets.
        """

    clear_frame(frame)

    Label(frame, text='UPDATE BOOK', font=('Arial', 20, 'bold')).place(relx=0.5, rely=0.1, anchor=CENTER)

    (form_frame, author_entry, title_entry) = show_book_information_on_frame(frame)

    Label(form_frame, text='ID:').grid(row=2, column=0, sticky="e", pady=5, padx=5)
    book_id_entry = Entry(form_frame)
    book_id_entry.grid(row=2, column=1, sticky="w", pady=5, padx=5)

    def back_button():
        show_frame(globals.all_frames[0])

    def submit_button():
        book_id = book_id_entry.get()
        author = author_entry.get()
        title = title_entry.get()

        bh.update_book(book_id, author, title)

        create_update_book_frame(frame)

    Button(form_frame, text='Back', command=back_button).grid(row=3, column=0, sticky='w', pady=5, padx=5)
    Button(form_frame, text='Submit', command=submit_button, bg='green', fg='white').grid(row=3, column=1, sticky='e', pady=5, padx=5)

def create_delete_book_frame(frame):
    """Creates and displays the book deletion interface within a tkinter frame.

        This function sets up a complete GUI form for updating book records,
        including all existing book information and an ID field to specify which book
        to delete. The interface includes:
        - A title label
        - A form with entry fields for all book details
        - A book ID field to identify which record to delete
        - Back and Submit buttons

        Args:
            frame (tk.Frame): The parent frame where the update interface will be placed.
                             This frame will be cleared before creating new widgets.
        """

    clear_frame(frame)

    Label(frame, text='DELETE BOOK', font=('Arial', 20, 'bold')).place(relx=0.5, rely=0.1, anchor=CENTER)

    show_books(frame)

    form_frame = Frame(frame)
    form_frame.place(relx=0.5, rely=0.7, anchor=CENTER)

    Label(form_frame, text='ID:').grid(row=0, column=0, sticky="e", pady=5, padx=5)
    book_id_entry = Entry(form_frame)
    book_id_entry.grid(row=0, column=1, sticky="w", pady=5, padx=5)

    def back_button():
        show_frame(globals.all_frames[0])

    def submit_button():
        book_id = book_id_entry.get()

        bh.delete_book(book_id)

        create_delete_book_frame(frame)

    Button(form_frame, text='Back', command=back_button).grid(row=1, column=0, sticky='w', pady=5, padx=5)
    Button(form_frame, text='Submit', command=submit_button, bg='green', fg='white').grid(row=1, column=1, sticky='e', pady=5, padx=5)

def create_rent_book_frame(frame):
    """Creates and displays the book rental interface within a tkinter frame.

            This function sets up a GUI for renting books from the library system, including:
            - A title label
            - A scrollable list of all existing customers and books
            - Back and submit buttons

            Args:
            frame (tk.Frame): The parent frame where the update interface will be placed.
                             This frame will be cleared before creating new widgets.
            """

    clear_frame(frame)

    Label(frame, text='RENT BOOK', font=('Arial', 20, 'bold')).place(relx=0.5, rely=0.1, anchor=CENTER)

    scrollbar1 = tk.Scrollbar(frame)
    listbox1 = tk.Listbox(frame, height=10, width=35, yscrollcommand=scrollbar1.set)

    listbox1.place(relx=0.25, rely=0.35, anchor=CENTER)
    scrollbar1.place(relx=0.44, rely=0.3, anchor=N)

    scrollbar1.config(command=listbox1.yview)

    try:
        customers_df = pd.read_csv(globals.customer_file, dtype={'PHONE': str})

        for _, row in customers_df.iterrows():
            listbox1.insert(tk.END, f"{row['ID']} - {row['NAME']}\n")
    except FileNotFoundError:
        listbox1.insert(tk.END, f"{globals.customer_file} not found.")

    scrollbar2 = tk.Scrollbar(frame)
    listbox2 = tk.Listbox(frame, height=10, width=35, yscrollcommand=scrollbar2.set)

    listbox2.place(relx=0.75, rely=0.35, anchor=CENTER)
    scrollbar2.place(relx=0.55, rely=0.3, anchor=N)

    scrollbar2.config(command=listbox2.yview)

    try:
        df = pd.read_csv(globals.book_file)

        for _, row in df.iterrows():
            listbox2.insert(tk.END,
                           f"{row['ID']} - {row['AUTHOR']} - {row['TITLE']}\n")
    except FileNotFoundError:
        listbox2.insert(tk.END, f"{globals.book_file} not found.")

    form_frame = Frame(frame)
    form_frame.place(relx=0.5, rely=0.7, anchor=CENTER)

    Label(form_frame, text='Customer ID:').grid(row=0, column=0, sticky="e", pady=5, padx=5)
    customer_id_entry = Entry(form_frame)
    customer_id_entry.grid(row=0, column=1, sticky="w", pady=5, padx=5)

    Label(form_frame, text='Book ID:').grid(row=1, column=0, sticky="e", pady=5, padx=5)
    book_id_entry = Entry(form_frame)
    book_id_entry.grid(row=1, column=1, sticky="w", pady=5, padx=5)

    def back_button():
        show_frame(globals.all_frames[0])

    def submit_button():
        customer_id = customer_id_entry.get()
        book_id = book_id_entry.get()

        bl.book_renting(customer_id, book_id)

        create_rent_book_frame(frame)

    Button(form_frame, text='Back', command=back_button).grid(row=3, column=0, sticky='w', pady=5, padx=5)
    Button(form_frame, text='Submit', command=submit_button, bg='green', fg='white').grid(row=3, column=1, sticky='e', pady=5, padx=5)

def create_return_book_frame(frame):
    """Creates and displays the book return interface within a tkinter frame.

               This function sets up a GUI for returning books from the library system, including:
               - A title label
               - A scrollable list of all existing customers and books
               - Back and submit buttons

               Args:
               frame (tk.Frame): The parent frame where the update interface will be placed.
                                This frame will be cleared before creating new widgets.
               """

    clear_frame(frame)

    Label(frame, text='RETURN BOOK', font=('Arial', 20, 'bold')).place(relx=0.5, rely=0.1, anchor=CENTER)

    scrollbar1 = tk.Scrollbar(frame)
    listbox1 = tk.Listbox(frame, height=10, width=35, yscrollcommand=scrollbar1.set)

    listbox1.place(relx=0.25, rely=0.35, anchor=CENTER)
    scrollbar1.place(relx=0.44, rely=0.3, anchor=N)

    scrollbar1.config(command=listbox1.yview)

    try:
        customers_df = pd.read_csv(globals.customer_file, dtype={'PHONE': str})

        for _, row in customers_df.iterrows():
            listbox1.insert(tk.END, f"{row['ID']} - {row['NAME']}\n")
    except FileNotFoundError:
        listbox1.insert(tk.END, f"{globals.customer_file} not found.")

    scrollbar2 = tk.Scrollbar(frame)
    listbox2 = tk.Listbox(frame, height=10, width=35, yscrollcommand=scrollbar2.set)

    listbox2.place(relx=0.75, rely=0.35, anchor=CENTER)
    scrollbar2.place(relx=0.55, rely=0.3, anchor=N)

    scrollbar2.config(command=listbox2.yview)

    try:
        df = pd.read_csv(globals.book_file)

        for _, row in df.iterrows():
            listbox2.insert(tk.END,
                            f"{row['ID']} - {row['AUTHOR']} - {row['TITLE']}\n")
    except FileNotFoundError:
        listbox2.insert(tk.END, f"{globals.book_file} not found.")

    form_frame = Frame(frame)
    form_frame.place(relx=0.5, rely=0.7, anchor=CENTER)

    Label(form_frame, text='Customer ID:').grid(row=0, column=0, sticky="e", pady=5, padx=5)
    customer_id_entry = Entry(form_frame)
    customer_id_entry.grid(row=0, column=1, sticky="w", pady=5, padx=5)

    Label(form_frame, text='Book ID:').grid(row=1, column=0, sticky="e", pady=5, padx=5)
    book_id_entry = Entry(form_frame)
    book_id_entry.grid(row=1, column=1, sticky="w", pady=5, padx=5)

    def back_button():
        show_frame(globals.all_frames[0])

    def submit_button():
        customer_id = customer_id_entry.get()
        book_id = book_id_entry.get()

        bl.book_returning(customer_id, book_id)

        create_return_book_frame(frame)

    Button(form_frame, text='Back', command=back_button).grid(row=3, column=0, sticky='w', pady=5, padx=5)
    Button(form_frame, text='Submit', command=submit_button, bg='green', fg='white').grid(row=3, column=1, sticky='e', pady=5, padx=5)


def show_frame(frame):
    """Manages application frame navigation and display logic.

        This central navigation function handles switching between all application frames,
        ensuring proper frame initialization and display. It serves as the main controller
        for the application's view system.

        Args:
            frame (tk.Frame): The target frame to display. Must be one of the frames
                            contained in globals.all_frames list.
        """

    if frame == globals.all_frames[0]:
        pass
    elif frame == globals.all_frames[1]:
        create_add_customer_frame(frame)
    elif frame == globals.all_frames[2]:
        create_update_customer_frame(frame)
    elif frame == globals.all_frames[3]:
        create_delete_customer_frame(frame)
    elif frame == globals.all_frames[4]:
        create_add_new_book_frame(frame)
    elif frame == globals.all_frames[5]:
        create_update_book_frame(frame)
    elif frame == globals.all_frames[6]:
        create_delete_book_frame(frame)
    elif frame == globals.all_frames[7]:
        create_rent_book_frame(frame)
    elif frame == globals.all_frames[8]:
        create_return_book_frame(frame)

    for f in globals.all_frames:
        f.pack_forget()

    frame.pack(fill='both', expand=True)

def show_window():
    """Initializes and displays the main application window for the Library Management System.

        This function serves as the entry point for the application's GUI, creating:
        - The main application window
        - All frame containers for different application views
        - The main menu interface with navigation

        Frame Structure:
            0: menu_frame - Main menu with navigation buttons
            1: add_customer_frame - Add customer interface
            2: update_customer_frame - Update customer interface
            3: delete_customer_frame - Delete customer interface
            4: add_book_frame - Add book interface
            5: update_book_frame - Update book interface
            6: delete_book_frame - Delete book interface
            7: rent_book_frame - Book rental interface
            8: return_book_frame - Book return interface

        Main Menu Features:
            - Welcome banner in large bold text
            - Customer operations buttons (left side):
                * Add (green)
                * Update (blue)
                * Delete (red)
            - Book operations buttons (right side):
                * Add (green)
                * Update (blue)
                * Delete (red)
            - Book transaction buttons (center bottom):
                * Rent (blue)
                * Return (blue)
        """

    window = Tk()
    window.title('Library')
    window.geometry('600x600')

    menu_frame = Frame(window)

    add_customer_frame = Frame(window)
    update_customer_frame = Frame(window)
    delete_customer_frame = Frame(window)
    add_book_frame = Frame(window)
    update_book_frame = Frame(window)
    delete_book_frame = Frame(window)
    rent_book_frame = Frame(window)
    return_book_frame = Frame(window)

    globals.all_frames = [menu_frame, add_customer_frame, update_customer_frame, delete_customer_frame, add_book_frame, update_book_frame, delete_book_frame, rent_book_frame, return_book_frame]

    Label(menu_frame, text='---- WELCOME TO THE LIBRARY! ----', font=('Arial', 20, 'bold')).place(relx=0.5, rely=0.1, anchor=CENTER)

    Button(menu_frame, text='Add New Customer', command=lambda: show_frame(add_customer_frame), width=20, height=1, font='Arial', fg='green').place(relx=0.25, rely=0.3, anchor=CENTER)
    Button(menu_frame, text='Update Customer', command=lambda: show_frame(update_customer_frame), width=20, height=1, font='Arial', fg='blue').place(relx=0.25, rely=0.4, anchor=CENTER)
    Button(menu_frame, text='Delete Customer', command=lambda: show_frame(delete_customer_frame), width=20, height=1, font='Arial', fg='red').place(relx=0.25, rely=0.5, anchor=CENTER)

    Button(menu_frame, text='Add New Book', command=lambda: show_frame(add_book_frame), width=20, height=1, font='Arial', fg='green').place(relx=0.75, rely=0.3, anchor=CENTER)
    Button(menu_frame, text='Update Book', command=lambda: show_frame(update_book_frame), width=20, height=1, font='Arial', fg='blue').place(relx=0.75, rely=0.4, anchor=CENTER)
    Button(menu_frame, text='Delete Book', command=lambda: show_frame(delete_book_frame), width=20, height=1, font='Arial', fg='red').place(relx=0.75, rely=0.5, anchor=CENTER)

    Button(menu_frame, text='Rent Book', command=lambda: show_frame(rent_book_frame), width=20, height=1, font='Arial', fg='blue').place(relx=0.5, rely=0.7, anchor=CENTER)
    Button(menu_frame, text='Return Book', command=lambda: show_frame(return_book_frame), width=20, height=1, font='Arial', fg='blue').place(relx=0.5, rely=0.8, anchor=CENTER)

    show_frame(menu_frame)

    window.mainloop()