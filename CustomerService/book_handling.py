import pandas as pd
import random
import datetime
import globals

def add_new_book(author, title):
    """Adds a new book to the library database.

        Generates a unique book ID, records creation date, and stores
        all book information including author and title.

        Args:
            author (str): Name of the book's author
            title (str): Title of the book

        Writes to:
            globals.book_file: Appends new book record
        """

    book_id = register_new_book()
    created = datetime.datetime.now().strftime('%Y-%m-%d')
    updated = created

    data = [[book_id, author, title, created, updated]]
    df = pd.DataFrame(data, columns=['ID', 'AUTHOR', 'TITLE', 'CREATED', 'UPDATED'])
    df.to_csv(globals.book_file, mode='a', header=False, index=False)

def update_book(book_id, author, title):
    """Updates existing book information in the library database.

        Args:
            book_id (str/int): ID of book to update
            author (str, optional): Updated author name]
            title (str, optional): Updated book title

        Returns:
            None: If book ID isn't found or file doesn't exist

        Raises:
            FileNotFoundError: If book file doesn't exist

        Writes to:
            globals.book_file: Updates modified fields with new date
        """

    try:
        books = pd.read_csv(globals.book_file)
    except FileNotFoundError:
        print("CSV file not found")
        return

    match = books['ID'].astype(str) == str(book_id)

    if not match.any():
        print('ID not fund')
        return

    if author:
        books.loc[match, 'AUTHOR'] = author
    if title:
        books.loc[match, 'TITLE'] = title

    books.loc[match, 'UPDATED'] = datetime.datetime.now().strftime('%Y-%m-%d')

    books.to_csv(globals.book_file, index=False)

def delete_book(book_id):
    """Removes a book from the library database.

        Args:
            book_id (str/int): ID of book to delete

        Returns:
            None: If book ID isn't found

        Writes to:
            globals.book_file: Removes specified book record
        """

    df = pd.read_csv(globals.book_file)

    if not (df['ID'].astype(str) == str(book_id)).any():
        print('No ID found')
        return

    df = df[df['ID'].astype(str) != str(book_id)]
    df.to_csv(globals.book_file, index=False)

def register_new_book():
    """Generates a unique 3-digit book ID not currently in use.

        Reads existing book IDs to ensure no duplicates are generated.

        Returns:
            int: A unique 3-digit book ID

        Raises:
            FileNotFoundError: If book file doesn't exist

        Note:
            Uses random number generation between 100-999 until unique ID found
        """

    df = pd.read_csv(globals.book_file)
    existing_ids = df['ID'].astype(str).str.strip()

    new_id = random.randint(100, 999)

    while True:
        if new_id not in existing_ids:
            return new_id