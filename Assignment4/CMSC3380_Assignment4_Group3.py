'''Group 3: Ethan Janovich, Luke Ruffing, John Gerega
   This is a database GUI program, the user will have 4 options
   They can add a book to the database, delete a book, update a book , or list all books
   Text widget accessed through https://www.geeksforgeeks.org/python-tkinter-text-widget/
   Each book has an id, title, authors, and a category
'''

#Library imports
from tkinter import *
import sqlite3
import tkinter
from tkinter import messagebox
from tkinter import ttk




#addBook function allows the user to add a book to the database
def addBook():
    #implementation of the add book page
    add_page = tkinter.Tk()
    add_page.title('Add Book')
    add_page.geometry('500x500')
    add_page.resizable(False, False)

    #Title label and placement
    add_Label = tkinter.Label(add_page, text = 'Add a Book', font = 40)
    add_Label.grid(row = 1, column = 0)

    #Entry label and placement
    entry_label = tkinter.Label(add_page, text = "Enter the book's id")
    entry_label.grid(row = 3, column = 0)
    book_entry = tkinter.Entry(add_page)
    book_entry.grid(row = 3, column = 1)

    #Entry label and placement
    entry_label2 = tkinter.Label(add_page, text = "Enter the book's title")
    entry_label2.grid(row = 4, column = 0)
    title_entry = tkinter.Entry(add_page)
    title_entry.grid(row = 4, column = 1)

    #Entry label and placement
    entry_label3 = tkinter.Label(add_page, text = "Enter the book's authors")
    entry_label3.grid(row = 5, column = 0)
    authors_entry = tkinter.Entry(add_page)
    authors_entry.grid(row = 5, column = 1)
    multiple_label = tkinter.Label(add_page, text = "(separate names with a ',' if multiple)").grid(row = 6, column = 0)

    #Entry label and placement
    selection = IntVar(master=add_page)
    selection.set(0)
    
    #Radiobutton implementation and placement
    entry_label4 = tkinter.Label(add_page, text = "Select the book's category:")
    entry_label4.grid(row = 7, column = 0)
    
    Radiobutton(add_page, text='Computer Science', variable=selection, value=1).grid(row = 7, column = 1, sticky = W)
    Radiobutton(add_page, text='Science Fiction', variable=selection, value=2).grid(row = 8, column = 1, sticky = W)
    Radiobutton(add_page, text='Mystery', variable=selection, value=3).grid(row = 9, column = 1, sticky = W)
    Radiobutton(add_page, text='Other', variable=selection, value=4).grid(row = 10, column = 1, sticky = W)

    
    #Submission button creation and placement
    add_submit = tkinter.Button(add_page, text = "Submit", command= lambda:addtoDb(book_entry.get(), title_entry.get(), authors_entry.get(), selection.get()))
    add_submit.grid(row = 11, column = 1)

    #exit button
    exit_add = tkinter.Button(add_page, text = "Exit", command=add_page.destroy)
    exit_add.grid(row = 11, column = 2)


    add_page.mainloop()

#add to database
def addtoDb(idnum, title, authors, category):
    #if any field is empty show an error
    if idnum == "" or title == "" or authors == "" or category == 0:
        tkinter.messagebox.showerror("Invalid Input", "All fields must be filled out")
        return
    
    #otherwise, try converting the id to an integer and show an error if it fails
    try:
        int(idnum)
    except ValueError:
        tkinter.messagebox.showerror("Invalid ID", "ID must be an integer")
        return
    
    #removes the extra spaces inbetween the authors names keeps the format "name, name, name"
    authors = ", ".join([author.strip() for author in authors.split(",") if author.strip()])
    
    if authors.endswith(","):
        authors = authors[:-1]

    #sets the category to the string value of the selected category
    category_list = ["Computer Science", "Science Fiction", "Mystery", "Other"]
    category = category_list[category - 1]

    #checks if the book already exists in the database, if so show an error
    cursor.execute("SELECT * FROM books")
    rows = cursor.fetchall()
    duplicate = False
    for row in rows:
        if int(idnum) == row[0]:
            tkinter.messagebox.showerror("Duplicate ID", "ID already exists")
            duplicate = True
    
    #if the book does not exist, try adding it to the database, if it fails show an error
    if duplicate == False:
        try:
                cursor.execute("INSERT INTO books VALUES (?, ?, ?, ?)", (idnum, title, authors, category))
                connection.commit()
                output_field.delete("1.0", tkinter.END)
                output_field.insert("1.0", "Book added successfully")
        except sqlite3.IntegrityError:
                tkinter.messagebox.showerror("Error", "Could not add to database")

            
#updateBook function allows the user to update a book in the database
def updateBook():
    #create the update page and set the title and size
    update_page = tkinter.Tk()
    update_page.title('Update a Book')
    update_page.geometry('500x500')
    update_page.resizable(False, False)

    #Title label and placement
    update_Label = tkinter.Label(update_page, text = 'Update a Book', font = 40)
    update_Label.grid(row = 1, column = 0)

    #Entry label and placement
    entry_label = tkinter.Label(update_page, text = "Enter the old book's id")
    entry_label.grid(row = 3, column = 0)
    old_book_entry = tkinter.Entry(update_page)
    old_book_entry.grid(row = 3, column = 1)


    #Entry label and placement
    entry_label = tkinter.Label(update_page, text = "Enter the updated book's id")
    entry_label.grid(row = 10, column = 0)
    new_book_entry = tkinter.Entry(update_page)
    new_book_entry.grid(row = 10, column = 1)

    #Entry label and placement
    entry_label2 = tkinter.Label(update_page, text = "Enter the updated book's title")
    entry_label2.grid(row = 11, column = 0)
    new_title_entry = tkinter.Entry(update_page)
    new_title_entry.grid(row = 11, column = 1)

    #Entry label and placement
    entry_label3 = tkinter.Label(update_page, text = "Enter the updated book's authors")
    entry_label3.grid(row = 12, column = 0)
    new_authors_entry = tkinter.Entry(update_page)
    new_authors_entry.grid(row = 12, column = 1)

    #multiple author label
    multiple_label = tkinter.Label(update_page, text="(separate names with a ',' if multiple)").grid(row = 13, column = 0)

    #Entry label and placement
    entry_label4 = tkinter.Label(update_page, text = "Select the updated book's category:")
    entry_label4.grid(row = 14, column = 0)

    #Radiobutton implementation and placement
    new_selection = IntVar(master=update_page)
    new_selection.set(0)
    
    Radiobutton(update_page, text='Computer Science', variable=new_selection, value=1).grid(row = 15, column = 1, sticky = W)
    Radiobutton(update_page, text='Science Fiction', variable=new_selection, value=2).grid(row = 16, column = 1, sticky = W)
    Radiobutton(update_page, text='Mystery', variable=new_selection, value=3).grid(row = 17, column = 1, sticky = W)
    Radiobutton(update_page, text='Other', variable=new_selection, value=4).grid(row = 18, column = 1, sticky = W)

    #Submission button creation and placement
    update_submit = tkinter.Button(update_page, text = "Submit", command= lambda:updatefromDb(old_book_entry.get(), new_book_entry.get(), new_title_entry.get(), new_authors_entry.get(), new_selection.get()))
    update_submit.grid(row = 19, column = 1)

    #exit button
    exit_update = tkinter.Button(update_page, text = "Exit", command=update_page.destroy)
    exit_update.grid(row = 19, column = 2)


    update_page.mainloop()

#update from database function allows the user to update a book in the database
def updatefromDb(oldidnum, idnum, title, authors, category):
    #if any field is empty show an error
    if oldidnum == "" or idnum == "" or title == "" or authors == "" or category == "":
        tkinter.messagebox.showerror("Invalid Input", "All fields must be filled out")
        return
    
    #try converting the entered old id to a number, otherwise show error
    try:
        int(oldidnum)
    except ValueError:
        tkinter.messagebox.showerror("Invalid Old ID", "Old ID must be an integer")
        return
    
    #try converting the entered new id to a number, otherwise show error
    try:
        int(idnum)
    except ValueError:
        tkinter.messagebox.showerror("Invalid ID", "ID must be an integer")
        return
    
    #removes the extra spaces inbetween the authors names keeps the format "name, name, name"
    authors = ", ".join([author.strip() for author in authors.split(",")])
    
    #gets the category to the string value of the selected category
    category_list = ["Computer Science", "Science Fiction", "Mystery", "Other"]
    category = category_list[category - 1]

    #checks if the book exists in the database, if not show an error
    cursor.execute("SELECT * FROM books WHERE id = ?", (oldidnum,))
    row = cursor.fetchone()
    if not row:
        tkinter.messagebox.showerror("Error", "No book found with the given old ID")
        return
    
    # try updating the book in the database, if it fails show an error
    try:
        cursor.execute(
        "UPDATE books SET id = ?, title = ?, authors = ?, category = ? WHERE id = ?",
        (idnum, title, authors, category, oldidnum))
        connection.commit()
        output_field.delete("1.0", tkinter.END)
        output_field.insert("1.0", "Book updated successfully")
        return True
    except sqlite3.IntegrityError:
        tkinter.messagebox.showerror("Error", "Could not update from database")
        return False
    
#addBook function allows the user to add a book to the database
def deleteBook():
    ##delete page creation and placement
    delete_page = tkinter.Tk()
    delete_page.title('Delete a Book')
    delete_page.geometry('500x500')
    delete_page.resizable(False, False)

    #Title label and placement
    delete_Label = tkinter.Label(delete_page, text = 'Delete a Book', font = 40)
    delete_Label.grid(row = 1, column = 0)

    #Entry label and placement
    entry_label = tkinter.Label(delete_page, text = "Enter the book's id")
    entry_label.grid(row = 3, column = 0)
    book_entry = tkinter.Entry(delete_page)
    book_entry.grid(row = 3, column = 1)

    #Entry label and placement
    entry_label2 = tkinter.Label(delete_page, text = "Enter the book's title")
    entry_label2.grid(row = 4, column = 0)
    title_entry = tkinter.Entry(delete_page)
    title_entry.grid(row = 4, column = 1)

    #Entry label and placement
    entry_label3 = tkinter.Label(delete_page, text = "Enter the book's authors")
    entry_label3.grid(row = 5, column = 0)
    authors_entry = tkinter.Entry(delete_page)
    authors_entry.grid(row = 5, column = 1)

    #Entry label and placement
    multiple_label = tkinter.Label(delete_page, text="(separate names with a ',' if multiple)").grid(row = 6, column = 0)
    entry_label4 = tkinter.Label(delete_page, text = "Select the book's category:")
    entry_label4.grid(row = 7, column = 0)

    #Radiobutton implementation and placement
    selection = IntVar(master=delete_page)
    selection.set(0)
    
    Radiobutton(delete_page, text='Computer Science', variable=selection, value=1).grid(row = 8, column = 1, sticky = W)
    Radiobutton(delete_page, text='Science Fiction', variable=selection, value=2).grid(row = 9, column = 1, sticky = W)
    Radiobutton(delete_page, text='Mystery', variable=selection, value=3).grid(row = 10, column = 1, sticky = W)
    Radiobutton(delete_page, text='Other', variable=selection, value=4).grid(row = 11, column = 1, sticky = W)

    #Submission button creation and placement
    delete_submit = tkinter.Button(delete_page, text = "Submit", command= lambda:deletefromDb(book_entry.get(), title_entry.get(), authors_entry.get(), selection.get()))
    delete_submit.grid(row = 12, column = 1)

    exit_delete = tkinter.Button(delete_page, text = "Exit", command=delete_page.destroy)
    exit_delete.grid(row = 12, column = 2)


    delete_page.mainloop()

#deleteBook function allows the user to delete a book from the database
def deletefromDb(idnum, title, authors, category):
    #if any field is empty show an error
    if idnum == "" or title == "" or authors == "" or category == "":
        tkinter.messagebox.showerror("Invalid Input", "All fields must be filled out")
        return
    #try converting the entered id to a number, otherwise show error
    try:
        int(idnum)
    except ValueError:
        tkinter.messagebox.showerror("Invalid ID", "ID must be an integer")
        return
    
    #removes the extra spaces inbetween the authors names keeps the format "name, name, name"
    authors = ", ".join([author.strip() for author in authors.split(",")])
    
    #sets the category to the string value of the selected category
    category_list = ["Computer Science", "Science Fiction", "Mystery", "Other"]
    category = category_list[category - 1]

    #checks if the book exists in the database, if not show an error
    cursor.execute("SELECT * FROM books WHERE id = ? AND title = ? AND authors = ? AND category = ?",
                (idnum, title, authors, category))
    book = cursor.fetchone()    
    
    if not book:
        tkinter.messagebox.showerror("Error", "No book found with the given ID, title, authors, and category")
        return
    
    #try deleting the book from the database, if it fails show an error
    try:
        cursor.execute(
        "DELETE FROM books WHERE id = ? AND title = ? AND authors = ? AND category = ?",
        (idnum, title, authors, category))
        connection.commit()
        output_field.delete("1.0", tkinter.END)
        output_field.insert("1.0", "Book deleted successfully")
    except sqlite3.IntegrityError:
        tkinter.messagebox.showerror("Error", "Could not delete from database")

#list books functions goes through database and lists all books in the text field
def listBooks():
    output_field.delete("1.0", tkinter.END)
    cursor.execute("SELECT * FROM books")
    rows = cursor.fetchall()
    i=0
    for row in rows:
        output_field.insert("end", f"ID: {row[0]}, Title: {row[1]}, Authors: {row[2]}, Category: {str(row[3])}\n\n")


#GUI implementation (title is Library, size is set, user cannot resize)
root = Tk()
root.title('Library')
root.geometry('500x500')
root.resizable(False, False)

#database implementation (connect to CMSC3380_Group3_Assignment4.db.db, make a cursor, create the table, insert a test value)
connection = sqlite3.connect("CMSC3380_Group3_Assignment4.db")
cursor = connection.cursor()
cursor.execute(
    "CREATE TABLE IF NOT EXISTS books(id INTEGER, title TEXT, authors TEXT, category TEXT)"
)

#Title label and placement
label1 = Label(root, text = 'Welcome to the Library!', font = 40)
label1.grid(row = 1, column = 1)

#Menu label and placement
m= Menu(root)
root.config(menu=m)

#add book menu option
add_m=Menu(m)
m.add_cascade(label='Add Book', menu=add_m)
category_m=Menu(add_m)
add_m.add_command(label='Add a new book', command=addBook)

#update menu option
update_m=Menu(m)
m.add_cascade(label='Update Book', menu=update_m)
update_m.add_command(label = "Update a book", command = updateBook)


#Delete menu option
delete_m=Menu(m)
m.add_cascade(label = "Delete book", menu = delete_m)
category_d = Menu(delete_m)
delete_m.add_command(label = "Delete a book", command = deleteBook)

#List all menu option
list_m = Menu(m)
m.add_command(label = "List all", command = listBooks)

#Instruction label and placement
instruction_label = tkinter.Label(root, text = "Please select an option from the menu")
instruction_label.grid(row = 2, column = 1)

#information label and placement
info_label = tkinter.Label(root, text = "The textfield will show your results after completing an operation")
info_label.grid(row = 4, column = 1)

#Output text field creation and placement
output_field = tkinter.Text(root, height = 20, width = 60, )
output_field.place(x=2, y=2, relwidth=1, relheight=1, anchor="nw")  # Adjusted placement
output_field.grid(row = 5, column = 0, columnspan = 4)

#Exit button creation and placement
exit_button = Button(root, text = "Exit", command=root.destroy)
exit_button.place(x = 250, y = 450)

#begin main loop
root.mainloop()