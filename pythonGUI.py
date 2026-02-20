# first python GUI

import tkinter as tk 

# 1. Create the root window
root = tk.Tk()
root.title("User Login")
root.geometry("400x400") # Width x Height


# declaring string variable 
# for storing name and password

username = tk.StringVar()
password = tk.StringVar()

# defining a function that will
# get the name and password and
# print them on the screen

def submit():
    user_name = username.get()
    user_password = password.get()

    print("The name is: " + user_name)
    print("The password is: " + user_password)

    username.set("")
    password.set("")



# creating a label for 
# name using widget Label
name_label = tk.Label(root, text = 'Username', font=('times new roman',12, 'bold'))

# creating a entry for input
# name using widget Entry

name_entry = tk.Entry(root, textvariable= username, font=('times new roman', 10, 'normal'))

# creating a label for password
password_label = tk.Label(root, text = 'Password', font=('times new roman', 10, 'bold'))

# creating an entry for password
password_entry = tk.Entry(root, textvariable= password, font=('times new roman', 10, 'normal'), show='*')

# creating a button using the widget
# button that will call the submit function

submit_btn = tk.Button(root, text='Submit', command=submit)

# placing the label and entry in 
# the required position using grid method
name_label.grid(row=0, column=1)
name_entry.grid(row=1, column=0)
password_label.grid(row=1, column=2)
password_entry.grid(row=1, column=2)
submit_btn.grid(row=2, column=3)

# performing an infinite loop
# for the window to display

root.mainloop()