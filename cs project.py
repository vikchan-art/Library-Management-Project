# -*- coding: utf-8 -*-
"""
Created on Mon Sep  2 16:43:10 2024

@author: gvgbc
"""

import sqlite3
import tkinter as tk
from tkinter import messagebox, simpledialog

# Database
def setup_database():
    conn = sqlite3.connect('library.db')
    cursor = conn.cursor()
    
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS books (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        author TEXT NOT NULL,
        genre TEXT NOT NULL,
        available INTEGER DEFAULT 1
    )
    ''')
    
    conn.commit()
    conn.close()

# Add Book 
def add_book():
    conn = sqlite3.connect('library.db')
    cursor = conn.cursor()
    
    title = simpledialog.askstring("Input", "Enter the book title:")
    author = simpledialog.askstring("Input", "Enter the author's name:")
    genre = simpledialog.askstring("Input", "Enter the genre:")
    
    if title and author and genre:
        cursor.execute('''
        INSERT INTO books (title, author, genre) VALUES (?, ?, ?)
        ''', (title, author, genre))
        
        conn.commit()
        messagebox.showinfo("Success", "Book added successfully!")
    
    conn.close()

# Search Book 
def search_book():
    conn = sqlite3.connect('library.db')
    cursor = conn.cursor()
    
    title = simpledialog.askstring("Input", "Enter the book title to search:")
    
    if title:
        cursor.execute('''
        SELECT title, author, genre, available FROM books WHERE title LIKE ?
        ''', (title,))
        
        book = cursor.fetchone()
        if book:
            available = "Yes" if book[3] == 1 else "No"
            messagebox.showinfo("Book Found", f"Title: {book[0]}\nAuthor: {book[1]}\nGenre: {book[2]}\nAvailable: {available}")
        else:
            messagebox.showwarning("Not Found", "Book not found in the library.")
    
    conn.close()

# Update Book 
def update_book():
    conn = sqlite3.connect('library.db')
    cursor = conn.cursor()
    
    title = simpledialog.askstring("Input", "Enter the book title to update:")
    
    if title:
        cursor.execute('SELECT * FROM books WHERE title LIKE ?', (title,))
        book = cursor.fetchone()
        
        if book:
            author = simpledialog.askstring("Input", "Enter the new author's name:")
            genre = simpledialog.askstring("Input", "Enter the new genre:")
            
            if author and genre:
                cursor.execute('''
                UPDATE books SET author = ?, genre = ? WHERE title = ?
                ''', (author, genre, title))
                
                conn.commit()
                messagebox.showinfo("Success", "Book details updated successfully.")
        else:
            messagebox.showwarning("Not Found", "Book not found in the library.")
    
    conn.close()

# Remove Book 
def remove_book():
    conn = sqlite3.connect('library.db')
    cursor = conn.cursor()
    
    title = simpledialog.askstring("Input", "Enter the book title to remove:")
    
    if title:
        cursor.execute('DELETE FROM books WHERE title LIKE ?', (title,))
        if cursor.rowcount > 0:
            conn.commit()
            messagebox.showinfo("Success", "Book removed successfully.")
        else:
            messagebox.showwarning("Not Found", "Book not found in the library.")
    
    conn.close()

# Display Books 
def display_books():
    conn = sqlite3.connect('library.db')
    cursor = conn.cursor()
    
    cursor.execute('SELECT title, author, genre, available FROM books')
    books = cursor.fetchall()
    
    if books:
        books_str = ""
        for book in books:
            available = "Yes" if book[3] == 1 else "No"
            books_str += f"Title: {book[0]}\nAuthor: {book[1]}\nGenre: {book[2]}\nAvailable: {available}\n\n"
        messagebox.showinfo("Books in Library", books_str)
    else:
        messagebox.showinfo("Library", "The library is empty.")
    
    conn.close()

# Borrow Book 
def borrow_book():
    conn = sqlite3.connect('library.db')
    cursor = conn.cursor()
    
    title = simpledialog.askstring("Input", "Enter the book title to borrow:")
    
    if title:
        cursor.execute('SELECT available FROM books WHERE title LIKE ?', (title,))
        book = cursor.fetchone()
        
        if book:
            if book[0] == 1:
                cursor.execute('UPDATE books SET available = 0 WHERE title = ?', (title,))
                conn.commit()
                messagebox.showinfo("Success", "Book borrowed successfully.")
            else:
                messagebox.showwarning("Unavailable", "Sorry, the book is currently borrowed.")
        else:
            messagebox.showwarning("Not Found", "Book not found in the library.")
    
    conn.close()

# Return Book 
def return_book():
    conn = sqlite3.connect('library.db')
    cursor = conn.cursor()
    
    title = simpledialog.askstring("Input", "Enter the book title to return:")
    
    if title:
        cursor.execute('SELECT available FROM books WHERE title LIKE ?', (title,))
        book = cursor.fetchone()
        
        if book:
            if book[0] == 0:
                cursor.execute('UPDATE books SET available = 1 WHERE title = ?', (title,))
                conn.commit()
                messagebox.showinfo("Success", "Book returned successfully.")
            else:
                messagebox.showinfo("Already Available", "The book is already available in the library.")
        else:
            messagebox.showwarning("Not Found", "Book not found in the library.")
    
    conn.close()

# Main 
def main():
    setup_database()  
    
    root = tk.Tk()
    root.title("Library Management System")
    root.geometry("400x400")
    
    tk.Button(root, text="Add Book", command=add_book).pack(pady=5)
    tk.Button(root, text="Search Book", command=search_book).pack(pady=5)
    tk.Button(root, text="Update Book", command=update_book).pack(pady=5)
    tk.Button(root, text="Remove Book", command=remove_book).pack(pady=5)
    tk.Button(root, text="Display Books", command=display_books).pack(pady=5)
    tk.Button(root, text="Borrow Book", command=borrow_book).pack(pady=5)
    tk.Button(root, text="Return Book", command=return_book).pack(pady=5)
    
    root.mainloop()

if __name__ == "__main__":
    main()
