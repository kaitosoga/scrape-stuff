from get_data import get_time
from tkinter import*
from tkinter import ttk
import threading
from time import sleep

times = []
def scrape():
    global times
    times = get_time("state, muncipality", "Münchenstein, Schaulager")

    r_to_sch = Label(sc, text=f"place0 - place1", font=("Courier", "15", "italic"), foreground="White", background="Black", anchor=CENTER)
    r_to_sch.place(x=750, y=250)
    r_to_sch.place_configure(anchor=CENTER)

    y = 300
    n1 = 0
    for _ in range(int(len(times)/2)):
        obj0 = times[n1]
        obj1 = times[n1+1]
        l = Label(sc, text=(obj0, obj1), anchor=CENTER, font=("Courier", "15", "italic"), foreground="White", background="Black")
        l.place(x=750, y=y)
        l.place_configure(anchor=CENTER)
        n1 += 2
        y += 30


def start_thread():
    scrape_thread = threading.Thread(target=scrape)
    scrape_thread.start()
    

def scrape2():
    global times
    times2 = get_time("tram station 1", "state, muncipality")

    sch_to_r = Label(sc, text=f"place0 - place1", font=("Courier", "15", "italic"), foreground="White", background="Black", anchor=CENTER)
    sch_to_r.place(x=750, y=270+int(len(times)/2)*30+70)
    sch_to_r.place_configure(anchor=CENTER)

    y = 270+int(len(times)/2)*30+120
    n1 = 0
    for _ in range (int(len(times2)/2)):
        obj0 = times2[n1]
        obj1 = times2[n1+1]
        l = Label(sc, text=(obj0, obj1), anchor=CENTER, font=("Courier", "15", "italic"), foreground="White", background="Black")
        l.place(x=750, y=y)
        l.place_configure(anchor=CENTER)
        n1 += 2
        y += 30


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