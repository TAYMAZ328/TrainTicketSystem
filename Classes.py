from datetime import datetime, timedelta
from random import randint
import csv
import os
from fpdf import FPDF

script_dir = os.path.dirname(os.path.abspath(__file__))

class Ticket:
    def __init__(self, id, customer_name, train, trip_id, wagon, room, bed):
        self.id = id
        self.customer_name = customer_name
        self.train = train
        self.trip_id = trip_id
        self.wagon = f"{int(wagon):02}"
        self.room = f"{int(room):02}"
        self.bed = f"{int(bed):02}"

class Train:
    def __init__(self, name, capacity, path, price , wagons=[]):
            self.name = name
            self.capacity = capacity
            self.path = path
            self.price = price
            self.wagons = wagons

class Wagon:
    def __init__(self, train, id, type, rooms, beds):
        self.train = train
        self.id = f"{int(id):02}"
        self.type = type
        self.rooms = f"{int(rooms):02}"
        self.beds = list(map(lambda a: f"{int(a):02}", beds.split('-')))

class Trip:
    def __init__(self, id, train, origin, destination, departure_time, arrival_time):
        self.id = id
        self.train = train
        self.origin = origin
        self.destination = destination
        self.departure_time = departure_time
        self.arrival_time = arrival_time

class Station:
    def __init__(self):
        self.trains = self.load_trains()
        self.trips = self.load_trips()
        self.tickets = self.load_tickets()

    def load_trains(self):

        with open(os.path.join(script_dir, "data\\trains.csv"), "r") as f:
            c = list(csv.DictReader(f))
            trains = []
            for item in c:
                t = Train(item['name'], item['capacity'], item['path'], item['price'])
                trains.append(t)

        with open(os.path.join(script_dir, "data\\wagons.csv"),"r") as f:
            c = list(csv.DictReader(f))
            for train in trains:
                for wagon in c:
                    if wagon['train'] == train.name:
                        w = Wagon(wagon['train'], wagon['id'], wagon['type'], wagon['rooms'], wagon['beds'])
                        train.wagons.append(w)
        return trains

    def load_trips(self):
        trips = []
        with open(os.path.join(script_dir, "data\\trips.csv"),"r") as f:
            c = list(csv.DictReader(f))
            for trip in c:
                t = Trip(trip['id'], trip['train'], trip['origin'], trip['destination'], trip['departure_time'], trip['arrival_time'])
                trips.append(t)
        return trips

    def load_tickets(self):
        tickets = []
        with open(os.path.join(script_dir, "data\\tickets.csv"),"r") as f:
            c = list(csv.DictReader(f))
            for ticket in c:
                t = Ticket(ticket['id'], ticket['customer_name'], ticket['train'], ticket['trip_id'],ticket['wagon'], ticket['room'], ticket['bed'])
                tickets.append(t)
        return tickets
   
    def save_tickets(self):
        with open(os.path.join(script_dir, "data\\tickets.csv"), 'w', newline='') as f:
            header = ["id","customer_name","train","trip_id","wagon","room","bed"]
            c = csv.DictWriter(f, fieldnames=header)
            c.writeheader()
            for i in self.tickets:
                c.writerow({"id":i.id, "customer_name":i.customer_name, "train":i.train, "trip_id":i.trip_id, "wagon":i.wagon, "room":i.room, "bed":i.bed})

    def save_trips(self):
        with open(os.path.join(script_dir, "data\\trips.csv"), 'w', newline='') as f:
            header = ["id", "train", "origin", "destination", "departure_time", "arrival_time"]
            c = csv.DictWriter(f, fieldnames=header)
            c.writeheader()
            for i in self.trips:
                c.writerow({"id":i.id, "train":i.train, "origin":i.origin, "destination":i.destination, "departure_time":i.departure_time, "arrival_time":i.arrival_time})
    
    def save_trains(self):
        wagons = []
        with open(os.path.join(script_dir, "data\\trains.csv"), 'w', newline='') as f:
            header = ["name", "capacity", "path", "price"]
            c = csv.DictWriter(f, fieldnames=header)
            c.writeheader()
            for i in self.trains:
                c.writerow({"name":i.name, "capacity":i.capacity, "path":i.path, "price":i.price})
                wagons.append(i.wagons)

        with open(os.path.join(script_dir, "data\\wagons.csv"), 'w', newline='') as f:
            header = ["train", "id", "type", "rooms", "beds"]
            c = csv.DictWriter(f, fieldnames=header)
            c.writeheader()
            for i in wagons:
                for j in i:
                    c.writerow({"train":j.train, "id":j.id, "type":j.type, "rooms":j.rooms, "beds":'-'.join(j.beds)})


    def find_available_trip(self, origin, destination, date):
        trips = []
        for trip in self.trips:
            if trip.origin == origin and trip.destination == destination and trip.departure_time.split()[0] == date:
                trips.append(trip)
        return trips
    
    def search_trips(self, id):
        trips = [trip for trip in self.load_trips() if trip.id == id]
        return trips

    def search_ticket(self, id):
        for ticket in self.load_tickets():
            if ticket.id == id:
                return ticket
        else:
            return None

    def search_train(self, name):
        trains = []
        for train in self.trains:
            if train.name == name:
                trains.append(train)
        return trains
    
    def generate_id(self, arg="ticket"):
        if arg == "ticket":
            ids = []
            for i in self.tickets:
                ids.append(int(i.id))
            while True:
                r = randint(10000000,99999999)
                if r not in ids:
                    return r

        elif arg == "trip":
            ids = []
            for i in self.trips:
                ids.append(int(i.id))
            while True:
                r = randint(100000,999999)
                if r not in ids:
                    return r

    # Check List
    def check_interuption(self, trip, fullname):
        dep = None
        for j in self.tickets:
            if j.customer_name == fullname and j.trip_id != trip:
                for k in self.trips:
                    if k.id == trip:
                        dep = k.departure_time

                    if k.id == j.trip_id and k.departure_time == dep:
                        raise Exception("This has reserved another Ticket at the same Departure Time")

    def check_selections(self, w, r, b):
        if w == "Select Wagon":
            raise Exception("Select a Wagon")
        elif r == "---":
            raise Exception("Select a Room")
        elif b == "---":
            raise Exception("Select a Bed")

        w, r, b = map(lambda a: f"{int(a):02}", [w.split()[0][1:], r.split()[1], b.split()[1]])
        return w, r, b

    def check_reserves(self, trip, w, r, b):
        for ticket in self.tickets:
            if ticket.trip_id == trip:
                if int(w) == int(ticket.wagon) and int(r) == int(ticket.room) and int(b) == int(ticket.bed):
                    raise Exception("This Bed is already Reserved.")

    def check_name(self, name, arg="Name"):
        if not name.isalpha():
            raise Exception(f"Enter only alphabet for {arg}")

    def check_path(self, path):
        try:
            path = path.split('-')
            if len(path) != 2:
                raise IndexError
            self.check_name(path[0], arg="Path")
            self.check_name(path[1], arg="Path")
        except IndexError:
            raise Exception("Invalid Path Format, Example: Tehran-Shiraz")
        except Exception as e:
            raise Exception(e)

    def check_price(self, price):
        if not price.isdigit():
            raise Exception("Price must be Numeric.")

    def check_num(self, wagon_id, rooms, beds):
        if not rooms.isdigit():
            raise Exception(f"Wagon ID: {wagon_id}, Rooms of must be Numerice.")
        elif not 2 <= int(rooms) <= 20:
            raise Exception(f"Wagon ID: {wagon_id}, Number of Rooms between 2-20")

        try:
            beds = beds.split('-')
            if len(beds) != int(rooms):
                raise Exception(f"Wagon ID: {wagon_id}, Number of Rooms is {rooms}, But {len(beds)} of their beds Number was Entered.")
            for i,bed in enumerate(beds, start=1):
                if int(bed) not in [2, 4, 6]:
                    raise Exception(f"Wagon ID: {wagon_id}, Every Room should contain eaither 02, 04 or 06 Beds. The Room {i} has {bed} Beds")
        except ValueError:
            raise Exception(f"Wagon ID: {wagon_id}, Each Beds Number must be Numeric.")
        except IndexError:
            raise Exception(f"Wagon ID: {wagon_id}, Invalid Format for Beds, Example for 4 Rooms: 04-02-06-04")
        return rooms, beds

    def check_train_name(self, name):
        for train in self.trains:
            if train.name == name:
                raise Exception("This Train already exists")

    def check_date(self, date):
        try:
            datetime.strptime(date, "%Y-%m-%d %H:%M")
        except:
            raise Exception(f"Invalid Date and Time, Correct Format: YYYY-MM-DD HH:MM")

    def check_train_path(self, path):
        if path == "No train Found":
            raise Exception("No such Train was Found")

        txt = path.split('To')
        return txt[0], txt[1]

    def check_trip_interruption(self, dep):
        for i in self.trips:
            if i.departure_time == dep:
                raise Exception(f"Interruption! : At this Date and Time The Trip ID: [{i.id}] with Train: [{i.train}] Will be Departed.")

    def check_train(self, name):
        for i in self.trains:
            if i.name == name:
                break
        else:
            raise Exception(f"The Train [{name}] does not exists.")

    def extract_last_trip(self, name):
        arrivals = []
        for i in self.trips:
            if i.train == name:
                arrivals.append(i.arrival_time)

        if arrivals:
            last_arrival = max(arrivals)
            for i in self.trips:
                if i.arrival_time == last_arrival:
                    destination = i.destination
                    origin = i.origin
                    break
        else:
            raise Exception("This Train has no Trips. Please add a Trip manualy and try again")

        return last_arrival, origin, destination
    
    def get_price(self, train):
        for i in self.trains:
            if i.name == train:
                return int(i.price)

    def extract_info(self, start, end, train=None):
        def get_dep(trip):
            for i in self.trips:
                if i.id == trip:
                    return i.departure_time

        def get_type(train, wagon_id):
            for i in self.trains:
                if i.name == train:
                    for wagon in i.wagons:
                        if int(wagon.id) == wagon_id and wagon.train == train:
                            return wagon.type

        # Best selling Trip
        trips = []
        for trip in self.trips:
            if start <= trip.departure_time <= end:
                count = sum(1 for ticket in self.tickets if ticket.trip_id == trip.id)
                trips.append([count, trip])
        trips.sort(key=lambda a: a[0], reverse=True)

        # Best selling Trip of the Train
        train_trips = []
        for i in trips:
            if i[1].train == train and start <= i[1].departure_time <= end:
                train_trips.append(i)

        # Best selling Train
        trains = []
        for i in self.trains:
                count_train = sum(j[0] for j in trips if i.name == j[1].train and start <= j[1].departure_time <= end)
                trains.append([count_train, i])
        trains.sort(key=lambda a: a[0], reverse=True)

        # Best Selling of wagon of Train
        wagons = [int(ticket.wagon) for ticket in self.tickets if ticket.train == train and start <= get_dep(ticket.trip_id) <= end]

        count_wagons = [[wagons.count(j), j, get_type(train, j)] for j in set(wagons)]
        count_wagons.sort(key=lambda a: a[0], reverse=True)
        max_wagons = count_wagons[:5]
            
        # Output
        return trips, trains, train_trips, max_wagons

    def buy_ticket(self, trip, fullname, wagon, room, bed):
        self.check_interuption(trip, fullname)
        wagon ,room ,bed = self.check_selections(wagon, room, bed)
        self.check_reserves(trip.id, wagon, room, bed)
        self.check_name(fullname)

        gen_id = self.generate_id()
        new = Ticket(gen_id, fullname, trip.train, trip.id, wagon, room, bed)
        self.tickets.append(new)
        self.save_tickets()

        print(f"A ticket submitted for {fullname} with Ticket-ID: {gen_id} for Trip-ID: {trip.id}")
        self.export_ticket_pdf(new)


    def add_train(self, name, path, price, wagons_list):
        self.check_name(name)
        self.check_train_name(name)
        self.check_path(path)
        self.check_price(price)
        if len(wagons_list) < 4: raise Exception("Number of Wagons must be at least 4.")
        capacity = 0

        wagons = []
        for i in wagons_list:
            if  i['type'].get() == "Type": raise Exception(f"Select Type of Wagon ID {i['id']}")
            rooms, beds = self.check_num(i['id'], i['rooms'].get(), i['beds'].get())

            capacity += sum(map(lambda a: int(a), beds))

            w = Wagon(name, i['id'], i['type'].get(), rooms, '-'.join(beds))
            wagons.append(w)

        new = Train(name.lower(), capacity, path.lower(), price, wagons)
        self.trains.append(new)
        self.save_trains()
        print(f"Train {name.lower()} added.")

    def add_trip(self, name, path, dep, arrival):
        origin, destination = self.check_train_path(path)
        self.check_date(dep)
        self.check_date(arrival)
        if dep >= arrival: raise Exception("Arrival Time can't be befor or same as Departure Time")
        self.check_trip_interruption(dep)

        gen_id = self.generate_id("trip")
        new = Trip(gen_id, name.lower(), origin.lower().strip(), destination.lower().strip(), dep, arrival)
        self.trips.append(new)
        self.save_trips()
        print(f"Trip {gen_id} added.")

    def add_auto_trip(self, name, num, duration):
        self.check_train(name)
        if not num.isdigit() and not 0 < int(num) < 31: raise Exception("Invalid number of Trips")
        if not duration.isdigit() and not 0 < int(duration) < 49: raise Exception("Invalid Duration Time, Example: HH")

        arrival , origin, destination = self.extract_last_trip(name)
        
        for i in range(int(num)):
            arrival = datetime.strptime(arrival, "%Y-%m-%d %H:%M")

            dep = arrival + timedelta(hours=1)
            arrival = dep + timedelta(hours=int(duration))
            dep = dep.strftime("%Y-%m-%d %H:%M")
            arrival = arrival.strftime("%Y-%m-%d %H:%M")

            origin, destination = destination, origin

            new = Trip(self.generate_id("trip"), name.lower(), origin.lower().strip(), destination.lower().strip(), dep, arrival)
            self.trips.append(new)

        self.save_trips()

    def del_ticket(self, id):
        self.tickets = [ticket for ticket in self.tickets if ticket.id != id]
        self.save_tickets()

    def del_trip(self, id):
        self.tickets = [ticket for ticket in self.tickets if ticket.trip_id != id]
        self.trips = [trip for trip in self.trips if trip.id != id]

        self.save_tickets()
        self.save_trips()

    def del_train(self, name):
        self.tickets = [ticket for ticket in self.tickets if ticket.train != name]
        self.trips = [trip for trip in self.trips if trip.train != name]
        self.trains = [train for train in self.trains if train.name != name]

        self.save_tickets()
        self.save_trips()
        self.save_trains()

    def export_ticket_pdf(self,ticket):
        tripID = ticket.trip_id
        found_trip = ""
        found_train = ""
        for trip in self.trips:
            if trip.id == tripID:
                found_trip = trip
        for train in self.trains:
            if train.name == ticket.train:
                found_train = train
        
        origin = found_trip.origin
        destination = found_trip.destination
        dep_time = found_trip.departure_time
        ari_time = found_trip.arrival_time
        price = found_train.price
        wagon_type = ""
        for wagon in found_train.wagons:
            if wagon.id == ticket.wagon:
                wagon_type = wagon.type

        pdf = FPDF(unit="mm")
        pdf.set_auto_page_break(auto=False)
        pdf.add_page()

        match wagon_type:
            case "normal":
                pdf.image(os.path.join(script_dir, "pics\\normal.jpg"), x=0, y=0, w=210, h=297)
            case "special":
                pdf.image(os.path.join(script_dir, "pics\\special.jpg"), x=0, y=0, w=210, h=297)
            case "vip":
                pdf.image(os.path.join(script_dir, "pics\\vip.jpg"), x=0, y=0, w=210, h=297)

        pdf.set_font("Arial", size=10)
        pdf.set_text_color(0, 0, 0)

        pdf.set_xy(65, 30)
        pdf.cell(0, 0, str(ticket.id), ln=True)

        pdf.set_xy(79, 37)
        pdf.cell(0, 0, ticket.customer_name, ln=True)

        pdf.set_xy(59, 44)
        pdf.cell(0, 0, origin, ln=True)

        pdf.set_xy(69, 51)
        pdf.cell(0, 0, destination, ln=True)

        pdf.set_xy(77, 58)
        pdf.cell(0, 0, dep_time, ln=True)

        pdf.set_xy(69, 65)
        pdf.cell(0, 0, ari_time, ln=True)

        pdf.set_xy(130, 29)
        pdf.cell(0, 0, ticket.train, ln=True)

        pdf.set_xy(133, 38)
        pdf.cell(0, 0, ticket.wagon, ln=True)

        pdf.set_xy(132, 47.5)
        pdf.cell(0, 0, ticket.room, ln=True)

        pdf.set_xy(129, 56)
        pdf.cell(0, 0, ticket.bed, ln=True)

        pdf.set_xy(131, 65)
        pdf.cell(0, 0, price, ln=True)
        pdf.output(f"{ticket.customer_name}-{ticket.id}.pdf")

    def print_report_in_terminal(self, train, start, end):
        for item in self.trains:
            if item.name == train:
                trips, trains, train_trips, max_wagons = self.extract_info(start, end, train)
                print(f"DATA FROM {{{start}}} TO {{{end}}}")
                print("\nBest-selling Trip")
                for i in trips[:5]:
                    print(f"Trip ID: {i[1].id} From {i[1].origin} To {i[1].destination} On {i[1].departure_time}, Train: {i[1].train}, with  [{i[0]}] Sales, Total Profit: {self.get_price(i[1].train) * i[0]}")

                print("\nBest-selling Train")
                for i in trains[:5]:
                    print(f"Train {i[1].name} Path {i[1].path} Soled [{i[0]}] Tickets so far, Total Profit: {i[0] * int(i[1].price)}")

                print(f"\nBest-selling Trips on the Train {{{train}}}")
                for i in train_trips[:5]:
                    print(f"For the Train {i[1].train}, Trip ID: {i[1].id} From {i[1].origin} To {i[1].destination} On {i[1].departure_time}, with [{i[0]}] Sales, Total Profit: {self.get_price(train) * i[0]}")

                print(f"\nBest-selling Wagon in the Train {{{train}}}")
                for i in max_wagons:
                    print(f"Wagon ID {i[1]} Type {i[2].upper()}, with [{i[0]}] Sales, Total Profit: {self.get_price(train) * i[0]}")
