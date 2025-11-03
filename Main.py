import customtkinter as ctk
from PIL import Image
import os
from Classes import *

#Global Settings
st = Station()
app = ctk.CTk()
app.geometry("1280x720")
app.title("Mazandaran Train Management System")
app.resizable(False, False)
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("green")
app.iconbitmap(os.path.join(script_dir, "pics\\icon.ico"))
script_dir = os.path.dirname(os.path.abspath(__file__))

main_frame = ctk.CTkFrame(app)
main_frame.pack(pady=0, padx=0, fill="both", expand=True)

def clear_frame():
    for widget in main_frame.winfo_children():
        widget.destroy()

def btn_clicked(value):
    match value:
        case "buy":
            load_buy()
        case "manage":
            manage_trains_or_trips()
        case "check":
            check()
        case "report":
            generate_report()
        case "home":
            load_home()

def load_ctk_image(path):
    pil_image = Image.open(os.path.join(script_dir, path))
    return ctk.CTkImage(light_image=pil_image, size=pil_image.size)

def create_home_button(master, image_path, bg_color, y_offset, hc, value):
    image = load_ctk_image(image_path)
    button = ctk.CTkButton(
        master=master,
        image=image,
        text="",
        fg_color=bg_color,
        bg_color="#c1dbb4",
        corner_radius=29,
        cursor="hand2",
        width=537,
        height=76,
        hover_color=hc,
        command= lambda: btn_clicked(value)
    )
    button.place(x=64, y=y_offset)
    return button

def load_home():
    clear_frame()
    bg_image = Image.open(os.path.join(script_dir, "pics\\background.png"))
    bg_ctk_image = ctk.CTkImage(light_image=bg_image, dark_image=bg_image, size=(1280, 720))
    background_label = ctk.CTkLabel(main_frame, image=bg_ctk_image, text="")
    background_label.place(x=0, y=0, relwidth=1, relheight=1)
    create_home_button(main_frame, "pics\\buy_btn.png", "#a3ba5f", 230,"#86994e", "buy")
    create_home_button(main_frame, "pics\\manage_btn.png", "#f5a826", 338,"#cc8d21", "manage")
    create_home_button(main_frame, "pics\\check_btn.png", "#e1a083", 449,"#c48b72", "check")
    create_home_button(main_frame, "pics\\report_btn.png", "#85a4bc", 561,"#748fa3", "report")

def search_trip_to_buy(origin, destination, date):
    trips = st.find_available_trip(origin, destination ,date)
    if trips:
        load_trip_list(trips)
    else:
        load_trip_notfound()

def search_ticket_to_cancel(id):
    ticket = st.search_ticket(id)
    if ticket:
        load_ticket_list(ticket)
    else:
        ticket_notfound()

def search_trip_to_del(id):
    trip = st.search_trips(id)
    if trip:
        load_trips(trip)
    else:
        load_trip_notfound("trips")

def search_train(name):
    train = st.search_train(name)
    if train:
        load_trains_list(train)
    else:
        train_notfound()

def load_trip_notfound(arg="tickets"):
    func = "load_buy()"
    if arg == "trips":
        func = "manage_trips()"

    clear_frame()
    bg_image = Image.open(os.path.join(script_dir, "pics\\notfound.png"))
    bg_ctk_image = ctk.CTkImage(light_image=bg_image, dark_image=bg_image, size=(1280, 720))
    background_label = ctk.CTkLabel(main_frame, image=bg_ctk_image, text="")
    background_label.place(x=0, y=0, relwidth=1, relheight=1)

    #return to home btn
    image = load_ctk_image("pics\\arrow.png")
    ctk.CTkButton(
        master=main_frame,
        image=image,
        text="",
        fg_color="#a3ba5f",
        bg_color="#c1dbb4",
        corner_radius=10,
        cursor="hand2",
        width=50,
        height=50,
        hover_color="#86994e",
        command= lambda: eval(func)
    ).place(x=20, y=20)

def ticket_notfound():
    clear_frame()
    bg_image = Image.open(os.path.join(script_dir, "pics\\notfound.png"))
    bg_ctk_image = ctk.CTkImage(light_image=bg_image, dark_image=bg_image, size=(1280, 720))
    background_label = ctk.CTkLabel(main_frame, image=bg_ctk_image, text="")
    background_label.place(x=0, y=0, relwidth=1, relheight=1)

    #return to home btn
    image = load_ctk_image("pics\\arrow.png")
    ctk.CTkButton(
        master=main_frame,
        image=image,
        text="",
        fg_color="#a3ba5f",
        bg_color="#c1dbb4",
        corner_radius=10,
        cursor="hand2",
        width=50,
        height=50,
        hover_color="#86994e",
        command= lambda: check()
    ).place(x=20, y=20)

def train_notfound(arg="train"):
    func = "manage_trains()"
    if arg == "trip":
        func = "add_trip_form()"

    clear_frame()
    bg_image = Image.open(os.path.join(script_dir, "pics\\train_notfound.png"))
    bg_ctk_image = ctk.CTkImage(light_image=bg_image, dark_image=bg_image, size=(1280, 720))
    background_label = ctk.CTkLabel(main_frame, image=bg_ctk_image, text="")
    background_label.place(x=0, y=0, relwidth=1, relheight=1)

    #return to home btn
    image = load_ctk_image("pics\\arrow.png")
    ctk.CTkButton(
        master=main_frame,
        image=image,
        text="",
        fg_color="#a3ba5f",
        bg_color="#c1dbb4",
        corner_radius=10,
        cursor="hand2",
        width=50,
        height=50,
        hover_color="#86994e",
        command= lambda: eval(func)
    ).place(x=20, y=20)

def load_trip_list(trips):
    # load trips to buy a ticket
    clear_frame()
    bg_image = Image.open(os.path.join(script_dir, "pics\\triplist.png"))
    bg_ctk_image = ctk.CTkImage(light_image=bg_image, dark_image=bg_image, size=(1280, 720))
    background_label = ctk.CTkLabel(main_frame, image=bg_ctk_image, text="")
    background_label.place(x=0, y=0, relwidth=1, relheight=1)

    #return to home btn
    image = load_ctk_image("pics\\arrow.png")
    ctk.CTkButton(
        master=main_frame,
        image=image,
        text="",
        fg_color="#a3ba5f",
        bg_color="#c1dbb4",
        corner_radius=10,
        cursor="hand2",
        width=50,
        height=50,
        hover_color="#86994e",
        command= lambda: load_buy()
    ).place(x=20, y=20)

    form_frame = ctk.CTkScrollableFrame(master=main_frame, fg_color="#c1dbb4",bg_color="#c1dbb4", corner_radius=0, width=1140, height=490,)
    form_frame.place(x=72, y=165)

    for trip in trips:
        item_frame = ctk.CTkFrame(form_frame, fg_color="#d5e5c9")
        item_frame.pack(pady=5, fill="x", padx=5)
        
        for i in st.trains:
            if trip.train == i.name:
                seats = int(i.capacity)
                price = i.price
                break
        
        res_seats = 0
        for i in st.tickets:
            if trip.id == i.trip_id:
                res_seats += 1

        label = ctk.CTkLabel(item_frame, font=("Arial",17), text=f'ID : {trip.id} | From "{trip.origin.capitalize()}" To "{trip.destination.capitalize()}" | Departure : {trip.departure_time} | Arrival : {trip.arrival_time} \n Train : {trip.train.capitalize()} | Price : {price} | Free Beds : {seats-res_seats}')
        label.pack(side="left", padx=10, pady = 10)

        button = ctk.CTkButton(item_frame, text="Buy Ticket",cursor="hand2",command=lambda t=trip: load_buyticket_form(t))
        button.pack(side="right", padx=10, pady = 10)

        if res_seats >= seats:
            button.configure(state="disabled")

def load_trips(trips):
    # load trips to delete
    clear_frame()
    bg_image = Image.open(os.path.join(script_dir, "pics\\triplist.png"))
    bg_ctk_image = ctk.CTkImage(light_image=bg_image, dark_image=bg_image, size=(1280, 720))
    background_label = ctk.CTkLabel(main_frame, image=bg_ctk_image, text="")
    background_label.place(x=0, y=0, relwidth=1, relheight=1)

    image = load_ctk_image("pics\\arrow.png")
    ctk.CTkButton(
        master=main_frame,
        image=image,
        text="",
        fg_color="#a3ba5f",
        bg_color="#c1dbb4",
        corner_radius=10,
        cursor="hand2",
        width=50,
        height=50,
        hover_color="#86994e",
        command= lambda: manage_trips()
    ).place(x=20, y=20)


    form_frame = ctk.CTkScrollableFrame(master=main_frame, fg_color="#c1dbb4",bg_color="#c1dbb4", corner_radius=0, width=1140, height=490,)
    form_frame.place(x=72, y=165)


    for trip in trips:
        item_frame = ctk.CTkFrame(form_frame, fg_color="#d5e5c9")
        item_frame.pack(pady=5, fill="x", padx=5)
        
        for i in st.trains:
            if trip.train == i.name:
                seats = int(i.capacity)
                break
        
        res_seats = 0
        for i in st.tickets:
            if trip.id == i.trip_id:
                res_seats += 1

        label = ctk.CTkLabel(item_frame, font=("Arial",17), text=f'ID : {trip.id} | From "{trip.origin.capitalize()}" To "{trip.destination.capitalize()}" | Departure : {trip.departure_time} | Arrival : {trip.arrival_time} | Train : {trip.train.capitalize()} | Free Beds : {seats-res_seats}')
        label.pack(side="left", padx=10, pady = 10)

        button = ctk.CTkButton(item_frame, text="Delete Trip",cursor="hand2",command=lambda: st.del_trip(trip.id))
        button.pack(side="right", padx=10, pady = 10)

def load_ticket_list(ticket):
    clear_frame()
    bg_image = Image.open(os.path.join(script_dir, "pics\\tickets.png"))
    bg_ctk_image = ctk.CTkImage(light_image=bg_image, dark_image=bg_image, size=(1280, 720))
    background_label = ctk.CTkLabel(main_frame, image=bg_ctk_image, text="")
    background_label.place(x=0, y=0, relwidth=1, relheight=1)

    #return to home btn
    image = load_ctk_image("pics\\arrow.png")
    ctk.CTkButton(
        master=main_frame,
        image=image,
        text="",
        fg_color="#a3ba5f",
        bg_color="#c1dbb4",
        corner_radius=10,
        cursor="hand2",
        width=50,
        height=50,
        hover_color="#86994e",
        command= lambda: check()
    ).place(x=20, y=20)


    form_frame = ctk.CTkScrollableFrame(master=main_frame, fg_color="#c1dbb4",bg_color="#c1dbb4", corner_radius=0, width=1140, height=490,)
    form_frame.place(x=72, y=165)


    item_frame = ctk.CTkFrame(form_frame, fg_color="#d5e5c9")
    item_frame.pack(pady=5, fill="x", padx=5)

    for trip in st.trips:
        if trip.train == ticket.train:
            break

    label = ctk.CTkLabel(item_frame, font=("Arial",17), text=f'ID : {ticket.id} | Passenger : "{ticket.customer_name.title()}" | Train :  "{ticket.train}" | Trip ID : {ticket.trip_id} | Wagon : {ticket.wagon} | Room : {ticket.room} | Bed : {ticket.bed}\nFrom  {trip.origin.capitalize()}  To  {trip.destination.capitalize()}  |  Departure Time : {trip.departure_time}  |  Arrival Time : {trip.arrival_time}')
    label.pack(side="left", padx=10, pady = 10)

    button = ctk.CTkButton(item_frame, text="Delete Ticket",cursor="hand2",command=lambda: st.del_ticket(ticket.id))
    button.pack(side="right", padx=10, pady = 10)

def load_trains_list(trains):
    clear_frame()
    bg_image = Image.open(os.path.join(script_dir, "pics\\available_trains.png"))
    bg_ctk_image = ctk.CTkImage(light_image=bg_image, dark_image=bg_image, size=(1280, 720))
    background_label = ctk.CTkLabel(main_frame, image=bg_ctk_image, text="")
    background_label.place(x=0, y=0, relwidth=1, relheight=1)

    #return to home btn
    image = load_ctk_image("pics\\arrow.png")
    ctk.CTkButton(
        master=main_frame,
        image=image,
        text="",
        fg_color="#a3ba5f",
        bg_color="#c1dbb4",
        corner_radius=10,
        cursor="hand2",
        width=50,
        height=50,
        hover_color="#86994e",
        command= lambda: load_home()
    ).place(x=20, y=20)


    form_frame = ctk.CTkScrollableFrame(master=main_frame, fg_color="#c1dbb4",bg_color="#c1dbb4", corner_radius=0, width=1140, height=490,)
    form_frame.place(x=72, y=165)


    for train in trains:
        item_frame = ctk.CTkFrame(form_frame, fg_color="#d5e5c9")
        item_frame.pack(pady=5, fill="x", padx=5)


        label = ctk.CTkLabel(item_frame, font=("Arial",17), text=f'Name : {train.name.capitalize()}  |  Path "{train.path.title()}"  |  Capacity "{train.capacity}"  |  Price : {train.price}  | {len(train.wagons)} Wagons')
        label.pack(side="left", padx=10, pady = 10)

        button = ctk.CTkButton(item_frame, text="Delete Train",cursor="hand2",command=lambda: st.del_train(train.name))
        button.pack(side="right", padx=10, pady = 10)


def load_buyticket_form(trip):
    clear_frame()
    bg_image = Image.open(os.path.join(script_dir, "pics\\buyticketform.png"))
    bg_ctk_image = ctk.CTkImage(light_image=bg_image, dark_image=bg_image, size=(1280, 720))
    background_label = ctk.CTkLabel(main_frame, image=bg_ctk_image, text="")
    background_label.place(x=0, y=0, relwidth=1, relheight=1)

    image = load_ctk_image("pics\\arrow.png")
    ctk.CTkButton(
        master=main_frame,
        image=image,
        text="",
        fg_color="#a3ba5f",
        bg_color="#c1dbb4",
        corner_radius=10,
        cursor="hand2",
        width=50,
        height=50,
        hover_color="#86994e",
        command= lambda: load_buy()
    ).place(x=20, y=20)

    form_frame = ctk.CTkFrame(master=main_frame, fg_color="#c1dbb4",bg_color="#c1dbb4", corner_radius=0, width=450, height=460)
    form_frame.place(x=416, y=180)

    ctk.CTkLabel(
    master=form_frame,
    text="Fullname :",
    font=("Arial", 14),
    text_color="#333333"
    ).place(x=20, y=30)
    fullname_entry = ctk.CTkEntry(
        master=form_frame,
        width=350,
        height=40,
        corner_radius=5,
        placeholder_text="FirstName LastName"
    )
    fullname_entry.place(x=20, y=60)

    wagon_options = []
    room_options = []
    bed_options = []

    for train in st.trains:
        if trip.train == train.name:
            for wagon in train.wagons:
                if wagon.train == trip.train:
                    item = f"W{wagon.id} ({wagon.type})"
                    wagon_options.append(item)

    selected_wagon = ctk.StringVar(value="Select Wagon")
    selected_room = ctk.StringVar(value="---")
    selected_bed = ctk.StringVar(value="---")

    def disable():
        selected_room.set("---")
        selected_bed.set("---")

    def on_wagon_selected(*args):
        if selected_wagon.get() in wagon_options:
            selected_bed.set("---")
    
            room_options.clear()
            bed_options.clear()
            wagon_id = selected_wagon.get().split()[0][1:]
            #load rooms
            for train in st.trains:
                if trip.train == train.name:
                    for wagon in train.wagons:
                        if wagon.train == train.name and wagon.id == wagon_id:
                            for room in range(int(wagon.rooms)):
                                room_options.append(f"Room {room+1}")

            room_menu.configure(values=room_options, state="normal")
        else:
            room_menu.configure(state="disabled")
            selected_room.set("---")

    def on_room_selected(*args):
        if selected_room.get() in room_options:
            bed_options.clear()

            wagon_id = selected_wagon.get().split()[0][1:]
            room_id = int(selected_room.get().split()[1])
            for train in st.trains:
                if trip.train == train.name:
                    for wagon in train.wagons:
                        if wagon.train == train.name and wagon.id == wagon_id:
                            res = []
                            for i in st.tickets:
                                if int(i.wagon) == int(wagon_id) and int(i.room) == room_id:
                                    res.append(int(i.bed))
                            for bed in range(int(wagon.beds[room_id-1])):
                                if bed+1 not in res:
                                    bed_options.append(f"Bed {bed+1}")

            bed_menu.configure(values=bed_options,state="normal")
        else:
            bed_menu.configure(state="disabled")
            selected_bed.set("---")

    wagon_menu = ctk.CTkOptionMenu(form_frame, values=wagon_options, variable=selected_wagon, command=lambda a: disable())
    wagon_menu.place(x=160,y=130)

    room_menu = ctk.CTkOptionMenu(form_frame, values=room_options, variable=selected_room, state="disabled")
    room_menu.place(x=160,y=170)

    bed_menu = ctk.CTkOptionMenu(form_frame, values=bed_options, variable=selected_bed, state="disabled")
    bed_menu.place(x=160,y=210)

    selected_wagon.trace_add("write", on_wagon_selected)
    selected_room.trace_add("write", on_room_selected)

    ctk.CTkButton(
    master=form_frame,
    text="Buy",
    font=("Arial", 20, "bold"),
    fg_color="#a3ba5f",
    hover_color="#86994e",
    width=350,
    height=50,
    command=lambda: st.buy_ticket(trip,fullname_entry.get(), selected_wagon.get(), selected_room.get(), selected_bed.get())
    ).place(x=45, y=290)

def load_buy():
    clear_frame()
    bg_image = Image.open(os.path.join(script_dir, "pics\\buyticket.png"))
    bg_ctk_image = ctk.CTkImage(light_image=bg_image, dark_image=bg_image, size=(1280, 720))
    background_label = ctk.CTkLabel(main_frame, image=bg_ctk_image, text="")
    background_label.place(x=0, y=0, relwidth=1, relheight=1)

    #return to home btn
    image = load_ctk_image("pics\\home_icon.png")
    ctk.CTkButton(
        master=main_frame,
        image=image,
        text="",
        fg_color="#a3ba5f",
        bg_color="#c1dbb4",
        corner_radius=10,
        cursor="hand2",
        width=50,
        height=50,
        hover_color="#86994e",
        command= lambda: load_home()
    ).place(x=20, y=20)

    # Form frame
    form_frame = ctk.CTkFrame(master=main_frame, fg_color="#c1dbb4",bg_color="#c1dbb4", corner_radius=0, width=400, height=370)
    form_frame.place(x=440, y=180)

    # Origin label and entry
    ctk.CTkLabel(
        master=form_frame,
        text="Origin:",
        font=("Arial", 14),
        text_color="#333333"
    ).place(x=20, y=30)
    origin_entry = ctk.CTkEntry(
        master=form_frame,
        width=350,
        height=40,
        corner_radius=5,
        placeholder_text="Enter origin city"
    )
    origin_entry.place(x=20, y=60)

    # Destination label and entry
    ctk.CTkLabel(
        master=form_frame,
        text="Destination:",
        font=("Arial", 14),
        text_color="#333333"
    ).place(x=20, y=110)
    destination_entry = ctk.CTkEntry(
        master=form_frame,
        width=350,
        height=40,
        corner_radius=5,
        placeholder_text="Enter destination city"
    )
    destination_entry.place(x=20, y=140)

    # Date label and entry
    ctk.CTkLabel(
        master=form_frame,
        text="Date:",
        font=("Arial", 14),
        text_color="#333333"
    ).place(x=20, y=190)
    date_entry = ctk.CTkEntry(
        master=form_frame,
        width=350,
        height=40,
        corner_radius=5,
        placeholder_text="YYYY-MM-DD"
    )
    date_entry.place(x=20, y=220)

    # Submit button
    ctk.CTkButton(
        master=form_frame,
        text="Search",
        font=("Arial", 20, "bold"),
        fg_color="#a3ba5f",
        hover_color="#86994e",
        width=350,
        height=50,
        command=lambda: search_trip_to_buy(origin_entry.get(), destination_entry.get(), date_entry.get())
    ).place(x=20, y=290)

def check():
    clear_frame()
    bg_image = Image.open(os.path.join(script_dir, "pics\\check_ticket_status.png"))
    bg_ctk_image = ctk.CTkImage(light_image=bg_image, dark_image=bg_image, size=(1280, 720))
    background_label = ctk.CTkLabel(main_frame, image=bg_ctk_image, text="")
    background_label.place(x=0, y=0, relwidth=1, relheight=1)

    #return to home btn
    image = load_ctk_image("pics\\home_icon.png")
    ctk.CTkButton(
        master=main_frame,
        image=image,
        text="",
        fg_color="#a3ba5f",
        bg_color="#c1dbb4",
        corner_radius=10,
        cursor="hand2",
        width=50,
        height=50,
        hover_color="#86994e",
        command= lambda: load_home()
    ).place(x=20, y=20)

    # Form frame
    form_frame = ctk.CTkFrame(master=main_frame, fg_color="#c1dbb4",bg_color="#c1dbb4", corner_radius=0, width=400, height=200)
    form_frame.place(x=442, y=270)

    ctk.CTkLabel(
        master=form_frame,
        text="Ticket ID:",
        font=("Arial", 14),
        text_color="#333333"
    ).place(x=20, y=30)
    id_entry = ctk.CTkEntry(
        master=form_frame,
        width=350,
        height=40,
        corner_radius=5,
        placeholder_text="Enter Ticket ID(8 Digits)"
    )
    id_entry.place(x=20, y=60)

    # Submit button
    ctk.CTkButton(
        master=form_frame,
        text="Search",
        font=("Arial", 20, "bold"),
        fg_color="#a3ba5f",
        hover_color="#86994e",
        width=350,
        height=50,
        command=lambda: search_ticket_to_cancel(id_entry.get())
    ).place(x=20, y=120)

def manage_trains():
    clear_frame()
    bg_image = Image.open(os.path.join(script_dir, "pics\\manage_trains.png"))
    bg_ctk_image = ctk.CTkImage(light_image=bg_image, dark_image=bg_image, size=(1280, 720))
    background_label = ctk.CTkLabel(main_frame, image=bg_ctk_image, text="")
    background_label.place(x=0, y=0, relwidth=1, relheight=1)

    #return to home btn
    image = load_ctk_image("pics\\home_icon.png")
    ctk.CTkButton(
        master=main_frame,
        image=image,
        text="",
        fg_color="#a3ba5f",
        bg_color="#c1dbb4",
        corner_radius=10,
        cursor="hand2",
        width=50,
        height=50,
        hover_color="#86994e",
        command= lambda: load_home()
    ).place(x=20, y=20)

    # Form frame
    form_frame = ctk.CTkFrame(master=main_frame, fg_color="#c1dbb4",bg_color="#c1dbb4", corner_radius=0, width=400, height=350)
    form_frame.place(x=440, y=180)

    ctk.CTkLabel(
        master=form_frame,
        text="Train Name",
        font=("Arial", 14),
        text_color="#333333"
    ).place(x=20, y=60)
    name_entry = ctk.CTkEntry(
        master=form_frame,
        width=350,
        height=40,
        corner_radius=5,
        placeholder_text="Enter Train Name"
    )
    name_entry.place(x=20, y=90)

    # Submit button
    ctk.CTkButton(
        master=form_frame,
        text="Search",
        font=("Arial", 20, "bold"),
        fg_color="#a3ba5f",
        hover_color="#86994e",
        width=350,
        height=50,
        command=lambda: search_train(name_entry.get())
    ).place(x=20, y=170)
    
    # Train Addition Button
    ctk.CTkButton(
        master=form_frame,
        text="Add Train",
        font=("Arial", 20, "bold"),
        fg_color="#a3ba5f",
        hover_color="#86994e",
        width=350,
        height=50,
        command=lambda: add_train_form()
    ).place(x=20, y=250)

def add_train_form():
    clear_frame()
    bg_image = Image.open(os.path.join(script_dir, "pics\\add_train.png"))
    bg_ctk_image = ctk.CTkImage(light_image=bg_image, dark_image=bg_image, size=(1280, 720))
    background_label = ctk.CTkLabel(main_frame, image=bg_ctk_image, text="")
    background_label.place(x=0, y=0, relwidth=1, relheight=1)

    #return to home btn
    image = load_ctk_image("pics\\arrow.png")
    ctk.CTkButton(
        master=main_frame,
        image=image,
        text="",
        fg_color="#a3ba5f",
        bg_color="#c1dbb4",
        corner_radius=10,
        cursor="hand2",
        width=50,
        height=50,
        hover_color="#86994e",
        command= lambda: manage_trains()
    ).place(x=20, y=20)

    # Form frame
    form_frame = ctk.CTkFrame(master=main_frame, fg_color="#c1dbb4",bg_color="#c1dbb4", corner_radius=0, width=530, height=500)
    form_frame.place(x=380, y=145)

    ctk.CTkLabel(
        master=form_frame,
        text="Name:",
        font=("Arial", 14),
        text_color="#333333"
    ).place(x=20, y=30)
    name_entry = ctk.CTkEntry(
        master=form_frame,
        width=280,
        height=40,
        corner_radius=5,
        placeholder_text="Enter Train Name"
    )
    name_entry.place(x=20, y=60)

    ctk.CTkLabel(
        master=form_frame,
        text="Path:",
        font=("Arial", 14),
        text_color="#333333"
    ).place(x=20, y=103)
    path_entry = ctk.CTkEntry(
        master=form_frame,
        width=150,
        height=40,
        corner_radius=5,
        placeholder_text="Train Path (xxx-yyy)"
    )
    path_entry.place(x=20, y=130)

    ctk.CTkLabel(
        master=form_frame,
        text="Price:",
        font=("Arial", 14),
        text_color="#333333"
    ).place(x=180, y=103)
    price_entry = ctk.CTkEntry(
        master=form_frame,
        width=120,
        height=40,
        corner_radius=5,
        placeholder_text="Each Ticket Price"
    )
    price_entry.place(x=180, y=130)

    scroll_frame = ctk.CTkFrame(form_frame)
    scroll_frame.place(x=20, y=200)
    scroll_frame = ctk.CTkScrollableFrame(form_frame, width=480)
    scroll_frame.place(x=10, y=200)

    wagons = []
    # Add wagon button
    add_wagon = ctk.CTkButton(
        master=form_frame,
        text="+ Add Wagon",
        font=("Arial", 10),
        fg_color="green",
        hover_color="#86994e",
        width=30,
        height=20,
        command=lambda: add_wagon_fields()
    )
    add_wagon.place(x=20, y=190)

    # Submit button
    ctk.CTkButton(
        master=form_frame,
        text="Submit",
        font=("Arial", 20, "bold"),
        fg_color="#a3ba5f",
        hover_color="#86994e",
        width=350,
        height=50,
        command=lambda: st.add_train(name_entry.get(), path_entry.get(), price_entry.get(), wagons)
    ).place(x=85, y=430)

    # wagon frames
    def add_wagon_fields():
        wagon_frame = ctk.CTkFrame(scroll_frame)
        wagon_frame.pack(pady=5, padx=5)
        id = len(wagons)+1
        ctk.CTkLabel(wagon_frame, text=f"Wagon ID: {id}").grid(row=0, column=0, padx=5)

        typestr = ctk.StringVar(value="Type")
        type_menu = ctk.CTkOptionMenu(wagon_frame, values=["vip", "normal", "special"], variable=typestr, width=80)
        type_menu.grid(row=0, column=1, padx=5)

        rooms_entry = ctk.CTkEntry(wagon_frame, width=30, placeholder_text="R")
        rooms_entry.grid(row=0, column=2, padx=5)
        
        beds_entry = ctk.CTkEntry(wagon_frame, placeholder_text="Beds of each Room, (04-06-04-02)", width=210)
        beds_entry.grid(row=0, column=3, padx=5)
        
        remove_btn = ctk.CTkButton(
            wagon_frame, 
            text="×", 
            width=25,
            height=20,
            fg_color="red",
            hover_color="dark red",
            command=lambda: remove_wagon(wagon_frame)
        )
        remove_btn.grid(row=0, column=4, padx=5)

        def remove_wagon(frame):
            for wagon in wagons:
                if wagon['frame'] == frame:
                    frame.destroy()
                    wagons.remove(wagon)
                    break

        wagons.append({
            'frame': wagon_frame,
            'id': id,
            'type': type_menu,
            'rooms': rooms_entry,
            'beds': beds_entry
        })

    # At least 4 Wagons
    for i in range(4):
        add_wagon_fields()

def manage_trips():
    clear_frame()
    bg_image = Image.open(os.path.join(script_dir, "pics\\manage_trips.png"))
    bg_ctk_image = ctk.CTkImage(light_image=bg_image, dark_image=bg_image, size=(1280, 720))
    background_label = ctk.CTkLabel(main_frame, image=bg_ctk_image, text="")
    background_label.place(x=0, y=0, relwidth=1, relheight=1)

    #return to home btn
    image = load_ctk_image("pics\\home_icon.png")
    ctk.CTkButton(
        master=main_frame,
        image=image,
        text="",
        fg_color="#a3ba5f",
        bg_color="#c1dbb4",
        corner_radius=10,
        cursor="hand2",
        width=50,
        height=50,
        hover_color="#86994e",
        command= lambda: load_home()
    ).place(x=20, y=20)

    # Form frame
    form_frame = ctk.CTkFrame(master=main_frame, fg_color="#c1dbb4",bg_color="#c1dbb4", corner_radius=0, width=400, height=350)
    form_frame.place(x=440, y=180)

    ctk.CTkLabel(
        master=form_frame,
        text="Trip ID:",
        font=("Arial", 14),
        text_color="#333333"
    ).place(x=20, y=60)
    id_entry = ctk.CTkEntry(
        master=form_frame,
        width=350,
        height=40,
        corner_radius=5,
        placeholder_text="Enter Trip ID(6 Digits)"
    )
    id_entry.place(x=20, y=90)

    # Submit button
    ctk.CTkButton(
        master=form_frame,
        text="Search",
        font=("Arial", 20, "bold"),
        fg_color="#a3ba5f",
        hover_color="#86994e",
        width=350,
        height=50,
        command=lambda: search_trip_to_del(id_entry.get())
    ).place(x=20, y=170)

    # Add trip Button
    ctk.CTkButton(
        master=form_frame,
        text="Add Trip",
        font=("Arial", 20, "bold"),
        fg_color="#a3ba5f",
        hover_color="#86994e",
        width=350,
        height=50,
        command=lambda: add_trip_form()
    ).place(x=20, y=250)

def add_trip_form():
    clear_frame()
    bg_image = Image.open(os.path.join(script_dir, "pics\\add_trip.png"))
    bg_ctk_image = ctk.CTkImage(light_image=bg_image, dark_image=bg_image, size=(1280, 720))
    background_label = ctk.CTkLabel(main_frame, image=bg_ctk_image, text="")
    background_label.place(x=0, y=0, relwidth=1, relheight=1)

    image = load_ctk_image("pics\\arrow.png")
    ctk.CTkButton(
        master=main_frame,
        image=image,
        text="",
        fg_color="#a3ba5f",
        bg_color="#c1dbb4",
        corner_radius=10,
        cursor="hand2",
        width=50,
        height=50,
        hover_color="#86994e",
        command= lambda: manage_trips()
    ).place(x=20, y=20)

    # Form frame
    form_frame = ctk.CTkFrame(master=main_frame, fg_color="#c1dbb4",bg_color="#c1dbb4", corner_radius=0, width=400, height=390)
    form_frame.place(x=445, y=210)

    ctk.CTkLabel(
        master=form_frame,
        text="Train Name:",
        font=("Arial", 14),
        text_color="#333333"
    ).place(x=20)
    name_entry = ctk.CTkEntry(
        master=form_frame,
        width=350,
        height=40,
        corner_radius=5,
        placeholder_text="Enter Train Name"
    )
    name_entry.place(x=20, y=30)

    ctk.CTkLabel(
        master=form_frame,
        text="Departure Date:",
        font=("Arial", 14),
        text_color="#333333"
    ).place(x=20, y=80)
    dep_entry = ctk.CTkEntry(
        master=form_frame,
        width=350,
        height=40,
        corner_radius=5,
        placeholder_text="YYYY-MM-DD HH:MM"
    )
    dep_entry.place(x=20, y=110)

    ctk.CTkLabel(
        master=form_frame,
        text="Arrival Date:",
        font=("Arial", 14),
        text_color="#333333"
    ).place(x=20, y=160)
    arrival_entry = ctk.CTkEntry(
        master=form_frame,
        width=350,
        height=40,
        corner_radius=5,
        placeholder_text="YYYY-MM-DD HH:MM"
    )
    arrival_entry.place(x=20, y=190)

    pathbtn = ctk.CTkButton(form_frame)
    pathbtn.configure(
                width=200,
                height=30,
                corner_radius=10,
                text="There's no train!",
                command= lambda: set_path_btn(pathbtn, name_entry.get())
            )
    pathbtn.place(x=90, y=250)

    # Submit button
    ctk.CTkButton(
        master=form_frame,
        text="Submit",
        font=("Arial", 20, "bold"),
        fg_color="#a3ba5f",
        hover_color="#86994e",
        width=350,
        height=50,
        command=lambda: st.add_trip(name_entry.get(), pathbtn.cget("text"), dep_entry.get(), arrival_entry.get())
    ).place(x=20, y=300)

    # Automatic Trip button
    ctk.CTkButton(
        master=form_frame,
        text="Automatic Trip Addition System",
        font=("Arial", 20, "bold"),
        fg_color="red",
        width=350,
        height=20,
        command=lambda: add_auto_trip_form()
    ).place(x=20, y=360)

def add_auto_trip_form():
    clear_frame()
    bg_image = Image.open(os.path.join(script_dir, "pics\\add_trip.png"))
    bg_ctk_image = ctk.CTkImage(light_image=bg_image, dark_image=bg_image, size=(1280, 720))
    background_label = ctk.CTkLabel(main_frame, image=bg_ctk_image, text="")
    background_label.place(x=0, y=0, relwidth=1, relheight=1)

    image = load_ctk_image("pics\\arrow.png")
    ctk.CTkButton(
        master=main_frame,
        image=image,
        text="",
        fg_color="#a3ba5f",
        bg_color="#c1dbb4",
        corner_radius=10,
        cursor="hand2",
        width=50,
        height=50,
        hover_color="#86994e",
        command= lambda: manage_trips()
    ).place(x=20, y=20)

    # Form frame
    form_frame = ctk.CTkFrame(master=main_frame, fg_color="#c1dbb4",bg_color="#c1dbb4", corner_radius=0, width=400, height=390)
    form_frame.place(x=440, y=220)

    ctk.CTkLabel(
        master=form_frame,
        text="Train Name:",
        font=("Arial", 14),
        text_color="#333333"
    ).place(x=20)
    name_entry = ctk.CTkEntry(
        master=form_frame,
        width=350,
        height=40,
        corner_radius=5,
        placeholder_text="Enter Train Name"
    )
    name_entry.place(x=20, y=30)

    ctk.CTkLabel(
        master=form_frame,
        text="Number of Trips to Generate: ",
        font=("Arial", 14),
        text_color="#333333"
    ).place(x=20, y=80)
    num_entry = ctk.CTkEntry(
        master=form_frame,
        width=350,
        height=40,
        corner_radius=5,
        placeholder_text="1-30"
    )
    num_entry.place(x=20, y=110)

    ctk.CTkLabel(
        master=form_frame,
        text="Trip Duration: ",
        font=("Arial", 14),
        text_color="#333333"
    ).place(x=20, y=160)
    dur_entry = ctk.CTkEntry(
        master=form_frame,
        width=350,
        height=40,
        corner_radius=5,
        placeholder_text="1-48"
    )
    dur_entry.place(x=20, y=190)

    # Submit button
    ctk.CTkButton(
        master=form_frame,
        text="Submit",
        font=("Arial", 20, "bold"),
        fg_color="#a3ba5f",
        hover_color="#86994e",
        width=350,
        height=50,
        command=lambda: st.add_auto_trip(name_entry.get(), num_entry.get(), dur_entry.get())
    ).place(x=20, y=300)

def set_path_btn(btn, name):
    if btn.cget("text") != "There's no train!":
        txt = btn.cget("text").split('To')
        origin, des = txt[1], txt[0]
        btn.configure(text=f"{origin} To {des}")

    else:
        for train in st.trains:
            if train.name == name:
                path = train.path.split('-')
                origin = path[0]
                des = path[1]
                btn.configure(text=f"{origin.capitalize()}   To   {des.capitalize()}")
                break
        else:
            btn.configure(text="There's no train!")

def manage_trains_or_trips():
    clear_frame()
    bg_image = Image.open(os.path.join(script_dir, "pics\\manage_trains_or_trips.png"))
    bg_ctk_image = ctk.CTkImage(light_image=bg_image, dark_image=bg_image, size=(1280, 720))
    background_label = ctk.CTkLabel(main_frame, image=bg_ctk_image, text="")
    background_label.place(x=0, y=0, relwidth=1, relheight=1)

    #return to home btn
    image = load_ctk_image("pics\\home_icon.png")
    ctk.CTkButton(
        master=main_frame,
        image=image,
        text="",
        fg_color="#a3ba5f",
        bg_color="#c1dbb4",
        corner_radius=10,
        cursor="hand2",
        width=50,
        height=50,
        hover_color="#86994e",
        command= lambda: load_home()
    ).place(x=20, y=20)

    # Form frame
    form_frame = ctk.CTkFrame(master=main_frame, fg_color="#c1dbb4",bg_color="#c1dbb4", corner_radius=0, width=400, height=300)
    form_frame.place(x=440, y=210)

    ctk.CTkButton(
        master=form_frame,
        text="Manage Trains",
        font=("Arial", 20, "bold"),
        fg_color="#a3ba5f",
        hover_color="#86994e",
        width=350,
        height=50,
        command=lambda: manage_trains()
    ).place(x=20, y=80)

    ctk.CTkButton(
        master=form_frame,
        text="Manage Trips",
        font=("Arial", 20, "bold"),
        fg_color="#a3ba5f",
        hover_color="#86994e",
        width=350,
        height=50,
        command=lambda: manage_trips()
    ).place(x=20, y=180)

def generate_report():
    clear_frame()
    bg_image = Image.open(os.path.join(script_dir, "pics\\generate-report.png"))
    bg_ctk_image = ctk.CTkImage(light_image=bg_image, dark_image=bg_image, size=(1280, 720))
    background_label = ctk.CTkLabel(main_frame, image=bg_ctk_image, text="")
    background_label.place(x=0, y=0, relwidth=1, relheight=1)

    #return to home btn
    image = load_ctk_image("pics\\home_icon.png")
    ctk.CTkButton(
        master=main_frame,
        image=image,
        text="",
        fg_color="#a3ba5f",
        bg_color="#c1dbb4",
        corner_radius=10,
        cursor="hand2",
        width=50,
        height=50,
        hover_color="#86994e",
        command= lambda: load_home()
    ).place(x=20, y=20)

    # Form frame
    form_frame = ctk.CTkFrame(master=main_frame, fg_color="#c1dbb4",bg_color="#c1dbb4", corner_radius=0, width=400, height=370)
    form_frame.place(x=440, y=180)

    ctk.CTkLabel(
        master=form_frame,
        text="Start Date:",
        font=("Arial", 14),
        text_color="#333333"
    ).place(x=20, y=30)
    start_entry = ctk.CTkEntry(
        master=form_frame,
        width=350,
        height=40,
        corner_radius=5,
        placeholder_text="YYYY-MM-DD"
    )
    start_entry.place(x=20, y=60)

    ctk.CTkLabel(
        master=form_frame,
        text="End Date:",
        font=("Arial", 14),
        text_color="#333333"
    ).place(x=20, y=110)
    end_entry = ctk.CTkEntry(
        master=form_frame,
        width=350,
        height=40,
        corner_radius=5,
        placeholder_text="YYYY-MM-DD"
    )
    end_entry.place(x=20, y=140)

    ctk.CTkLabel(
        master=form_frame,
        text="Train Name:",
        font=("Arial", 14),
        text_color="#333333"
    ).place(x=20, y=190)
    train_entry = ctk.CTkEntry(
        master=form_frame,
        width=350,
        height=40,
        corner_radius=5,
        placeholder_text="Enter the name of train"
    )
    train_entry.place(x=20, y=220)

    # Submit button
    ctk.CTkButton(
        master=form_frame,
        text="Generate",
        font=("Arial", 20, "bold"),
        fg_color="#a3ba5f",
        hover_color="#86994e",
        width=350,
        height=50,
        command=lambda: st.print_report_in_terminal(train_entry.get(), start_entry.get(), end_entry.get())
    ).place(x=20, y=290)

load_home()
app.mainloop()