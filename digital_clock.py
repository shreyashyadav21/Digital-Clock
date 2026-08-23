import tkinter as tk
from time import strftime
from tkinter import font

root=tk.Tk()
root.title("Digital CLOCK") #to set the title of the window
 
def time():
    string =strftime('%H:%M:%S %p \n')# to get the current time in the format of hours, minutes, seconds and AM/PM
    label.config(text=string)#assigning the string to the label
    label.after(1000,time)#to update the time every second

label=tk.Label(root,font=('calibri',40,'bold'),background='yellow',foreground='black')#to set the font, background and foreground color of the label
label.pack(anchor='center')#to set the position of the label in the center of the window

time()#calling the time function to display the time
root.mainloop()#to keep the window open and running

