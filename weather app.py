import requests
from tkinter import *
from tkinter import messagebox
from PIL import ImageTk, Image

api_key = '0901a587279a48bed0f2802f04402ea3'

root = Tk()
root.title("Weather App")
root.iconbitmap("wicon.ico")
root.geometry("270x180")
root.resizable(False, False)

global city_name
city_name = ""
x = 5
comment = "Good Work"

condition = StringVar()
condition.set('temperature')
options = [
    "temperature",
    "weather",
    "humidity",
    "Wind Speed",
    "pressure"
]

bg_image = ImageTk.PhotoImage(Image.open("image1.jpg"))
bg_label = Label(root, image=bg_image)
bg_label.place(x=0, y=0, relwidth=1, relheight=1)

label2 = Label(root, text="Results here")
label2.grid(row=3, column=2)

def rating():
    rt = Toplevel(root)
    rt.title("Rating")
    rt.geometry("250x200")
    rt.iconbitmap("icon.ico")
    rt.resizable(False, False)

    rate = [
        ("Disaster", 1),
        ("Not Bad", 2),
        ("Good", 3),
        ("Very Good", 4),
        ("Excellent", 5),
    ]

    r = IntVar()
    r.set(5)

    def close():
        global x
        x = r.get()
        global comment
        comment = e_entry.get()
        rt.destroy()
        rate_button.destroy()
        stars = "⭐" * x
        messagebox.showinfo("Rating", f"Thank you for\n{stars} Rating")

    for text, value in rate:
        Radiobutton(rt, text=text, variable=r, value=value).pack(anchor="w")

    e_label = Label(rt, text="Comment Here")
    e_label.pack()

    e_entry = Entry(rt)
    e_entry.insert(0, "Good Work")
    e_entry.pack()

    e_button = Button(rt, text="Rate", command=close)
    e_button.pack()

def on_click():
    city_name = entry1.get()
    temp = condition.get()

    if city_name:
        url = f'https://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={api_key}&units=metric'
        response = requests.get(url)
        data = response.json()
        try:
            if temp == "weather":
                label2.config(text="Weather: " + str(data['weather'][0]['description']))
            elif temp == "temperature":
                label2.config(text="Temperature: " + str(data['main']['temp']) + " degrees")
            elif temp == "humidity":
                label2.config(text="Humidity: " + str(data['main']['humidity']) + " AH")
            elif temp == "Wind Speed":
                label2.config(text="Wind Speed: " + str(data['wind']['speed']) + " Meters/s")
            elif temp == "pressure":
                label2.config(text="Pressure: " + str(data['main']['pressure']) + " hPa")
        except KeyError:
            messagebox.showwarning("Warning", "Please Enter a Valid city name")
    else:
        messagebox.showwarning("Warning", "Please Enter a Valid city name")

def exit_button():
    if messagebox.askokcancel("EXIT", "Exiting program"):
        root.destroy()

entry1 = Entry()
entry1.insert(0, "Hyderabad")
entry1.grid(row=0, column=2)

drop1 = OptionMenu(root, condition, *options)
drop1.grid(row=1, column=2)

button1 = Button(root, text="Go", command=on_click, fg="green")
button1.grid(row=2, column=2)

exit_button = Button(root, text="EXIT", command=exit_button, padx=15, pady=6, fg="red")
exit_button.grid(row=8, column=2)

rate_button = Button(root, text="Rate App", command=rating)
rate_button.grid(row=7, column=2)

scrap = Label(root, text="       ")
scrap.grid(row=0, column=0)

root.mainloop()

print("Rating:", x)
print("Comment:", comment)
