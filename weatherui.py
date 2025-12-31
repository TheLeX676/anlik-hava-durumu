import tkinter as tk
import requests


root = tk.Tk()
root.title("Hava Durumu")
root.geometry("400x300")
root.config(bg="#2c3e50")


title = tk.Label(root,text=" Hava Durumu Uygulaması",font=("Arial", 18, "bold"),fg="white",bg="#2c3e50")
title.pack(pady=20)


city_label = tk.Label(root,text="Şehir adı gir:",fg="white",bg="#2c3e50",font=("Arial", 12))
city_label.pack()


city_entry = tk.Entry(root,font=("Arial", 12),width=20)
city_entry.pack(pady=10)


weather_label = tk.Label(root,text="",fg="white",bg="#2c3e50",font=("Arial", 14))
weather_label.pack(pady=10)


def get_weather():
    city = city_entry.get()
    if city == "":
        weather_label.config(text="Lütfen bir şehir girin")
        return


    geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}"
    geo_req = requests.get(geo_url).json()

    if "results" in geo_req:
        latitude = geo_req["results"][0]["latitude"]
        longitude = geo_req["results"][0]["longitude"]


        weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current_weather=true"
        r = requests.get(weather_url)

        if r.status_code == 200:
            data = r.json()
            temp = data["current_weather"]["temperature"]
            weather_label.config(text=f"{city} sıcaklığı: {temp} °C")
        else:
            weather_label.config(text="Veri alınamadı!")
    else:
        weather_label.config(text="Şehir bulunamadı!")


get_weather_btn = tk.Button(root,text="Hava Durumunu Getir",font=("Arial", 12, "bold"),bg="#3498db",fg="white",width=20,height=2,command=get_weather)
get_weather_btn.pack(pady=15)


root.bind("<Return>", lambda e: get_weather())


root.mainloop()
