from get_data import get_time
from tkinter import*
from tkinter import ttk
import threading
from time import sleep

def create_grid(data, tree):
    for row in data:
        tree.insert("", "end", values=row)
        
def scrape():
    times = get_time("state 1, muncipality", "other station")

    tree = ttk.Treeview(sc, columns=("Arrival", "Departure"), show="headings")
    tree.tag_configure(tagname="Most Used", background="Black", foreground="White", font=("Courier", "20", "italic"))
    tree.heading("Arrival", text="Arrvial", anchor=CENTER)
    tree.heading("Departure", text="Departure", anchor=CENTER)
    tree.column("Arrival", width=153, anchor=CENTER)
    tree.column("Departure", width=153, anchor=CENTER)
    tree.pack(pady=270)

    create_grid(times, tree)

    r_to_sch = Label(sc, text=f"muncipality - Schaulager\n{times}", font=("Courier", "15", "italic"), foreground="White", background="Black", anchor=CENTER)
    r_to_sch.pack(pady=250)


def start_thread():
    scrape_thread = threading.Thread(target=scrape)
    scrape_thread.start()
    



#########


def create_grid2(data, tree):
    for row in data:
        tree.insert("", "end", values=row)
        
def scrape2():
    times2 = get_time("other station", "muncipality BL, muncipality")

    tree2 = ttk.Treeview(sc, columns=("Arrival", "Departure"), show="headings")
    tree2.tag_configure(tagname="Most Used", background="Black", foreground="White", font=("Courier", "20", "italic"))
    tree2.heading("Arrival", text="Arrvial", anchor=CENTER)
    tree2.heading("Departure", text="Departure", anchor=CENTER)
    tree2.column("Arrival", width=153, anchor=CENTER)
    tree2.column("Departure", width=153, anchor=CENTER)
    tree2.pack(pady=550)
    print("packed")

    create_grid2(times2, tree2)

    sch_to_r = Label(sc, text=f"muncipality - Schaulager\n{times2}", font=("Courier", "15", "italic"), foreground="White", background="Black", anchor=CENTER)
    sch_to_r.pack(pady=500)


def start_thread2():
    scrape_thread2 = threading.Thread(target=scrape2)
    scrape_thread2.start()


sc = Tk()
sc.geometry("1500x800")
sc.config(bg="Black")
sc.resizable(False, False)

title = Label(sc, text="TNW Tarifverbund Nordwestschweiz - Scraped Data", background="black", foreground="White", font=("Courier", "24", "italic"), anchor=CENTER)
title.pack(pady=50)

sc.after(0, start_thread)

sc.after(1000, start_thread2)

    













sc.mainloop()