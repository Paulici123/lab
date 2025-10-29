from datetime import datetime



def create_concert(artist, city, date, ticket_price):
    concert = {"artist":artist, "city":city, "date":date, "ticket_price":ticket_price}
    return concert


def print_concerts_by_date_and_city(lst):
    start_date_str = input("Enter the start date of the interval (DD/MM/YYYY): ")
    end_date_str = input("Enter the end date of the interval (DD/MM/YYYY): ")
    search_city = input("Enter the city to filter by: ")

    try:
        start_date_obj = datetime.strptime(start_date_str, "%d/%m/%Y")
        end_date_obj = datetime.strptime(end_date_str, "%d/%m/%Y")
    except ValueError:
        print("Invalid date format. Please use DD/MM/YYYY.")
        return
    found_count = 0

    for concert in lst:
        city_matches = concert["city"] == search_city
        
        if city_matches:
            try:
                concert_date_obj = datetime.strptime(concert["date"], "%d/%m/%Y")
                
                if start_date_obj <= concert_date_obj <= end_date_obj:
                    print(f"Artist: {concert['artist']}, Date: {concert['date']}, Price: ${concert['ticket_price']:.2f}")
                    found_count += 1
            except ValueError:
                pass


def print_sorted_concerts_by_date(lst):
    start_date_str = input("Start date:")
    end_date_str = input("End date: ")
    found_concerts = []

    try:
        start_date_obj = datetime.strptime(start_date_str, "%d/%m/%Y")
        end_date_obj = datetime.strptime(end_date_str, "%d/%m/%Y")
    except ValueError:
        print("Invalid date format. Please use DD/MM/YYYY.")
        return
    
    for concert in lst:
        try:
            concert_date_obj = datetime.strptime(concert["date"], "%d/%m/%Y")
            if start_date_obj <= concert_date_obj <= end_date_obj:
                found_concerts.append(concert)
        except ValueError:
            pass
    sorted_concerts = sorted(found_concerts, key=lambda concert: concert['ticket_price'])

    print(f"\n--- Concerts from {start_date_str} to {end_date_str} (Sorted by Price) ---")
    for concert in sorted_concerts:
        print(f"Price: ${concert['ticket_price']} | Artist: {concert['artist']}, City: {concert['city']}, Date: {concert['date']}")

def concerts_per_city(lst):
    concert_cities = {}
    for concert in lst:
        city = concert["city"]
        if city in concert_cities:
            concert_cities[city] += 1
        else:
            concert_cities[city] = 1

    for city, count in concert_cities.items():
        print(f"{city}: {count} concerts")
            




def average_ticket_price(lst):
    artist = input("Artist: ")
    total = 0
    cnt = 0
    for concert in lst:
        if concert["artist"] == artist:
            cnt += 1
            total += concert["ticket_price"]
    if cnt > 0:
        average = total / cnt
        print(average)
    else:
        print(f"No concerts found for artist: {artist}")
    

def print_concert_from_artist_lower_price(lst):
    artist = input("Artist")
    price = float(input("Price"))
    for concert in lst:
        if concert["artist"] == artist and float(concert["ticket_price"]) < price:
            print(f"City: {concert["city"]}, Date: {concert["date"]}, Price: ${concert["ticket_price"]:.2f}")

def print_concert_from_artist_in_city(lst):
    city = input("City: ")
    artist = input("Artist: ")
    for concert in lst:
        if concert["city"] == city and concert["artist"] == artist:
             print(f"Date: {concert["date"]}, Price: ${concert["ticket_price"]:.2f}")


def print_concert_from_city(lst):
    city = input("City: ")
    for concert in lst:
        if concert["city"] == city:
             print(f"Artist: {concert["artist"]}, Date: {concert["date"]}, Price: ${concert["ticket_price"]:.2f}")




def remove_concerts_by_date(lst):
    start_date_str = input("Start date: ")
    end_date_str = input("End date: ")

    start_date = datetime.strptime(start_date_str, "%d/%m/%Y")
    end_date = datetime.strptime(end_date_str, "%d/%m/%Y")

    i = len(lst) - 1

    while i >= 0:
        concert = lst[i]
        concert_date = datetime.strptime(concert["date"], "%d/%m/%Y")
        if start_date <= concert_date <= end_date:
            del lst[i]
        i -= 1

def remove_concerts_by_price(lst):
    upper_bound = float(input("Upper price bound: "))
    lower_bound = float(input("Lower price bound: "))

    i = len(lst) - 1

    while i >= 0:
        concert = lst[i]
        if concert["ticket_price"] >= lower_bound and concert["ticket_price"] <= upper_bound:
            del lst[i]
        i -= 1


def remove_concerts_by_artist(lst):
    deleted_artist = input("Artist to be deleted: ")
    
    i = len(lst) - 1

    while i >= 0:
        concert = lst[i]
        if concert["artist"] == deleted_artist:
            del lst[i]
        i -= 1

    

def modify_concert(lst):
    search_artist = input("Enter the artist of the concert you want to modify: ")
    search_city = input("Enter the city of the concert you want to modify: ")

    found_concert = None

    for concert in lst:
        if concert["artist"] == search_artist and concert["city"] == search_city:
            found_concert = concert
            break
    
    if found_concert:
        print(f"Found concert: {found_concert["artist"]} in {found_concert["city"]}")
        print(f"Current date: {found_concert["date"]}, Current price: {found_concert["ticket_price"]}")

        new_date = input("Enter new date: ")
        new_price = input("Enter new price: ")

        found_concert["date"] = new_date
        found_concert["ticket_price"] = float(new_price)
    else:
        print("Sorry, a concert by that artist in that city could not be found.")



def print_menu():
    print("1. Add new concert")
    print("2. Modify an existing concert (date or price)")
    print("3. Delete all concerts for an artist")
    print("4. Delete all concerts with the price in a given interval")
    print("5. Delete all concerts taking place in a given interval")
    print("X. Exit")





def run_menu():
    lst = []
    while True:
        option = input("Enter option: ")
        if option == "X":
            break
        elif option == "1":
            artist = input("Artist: ")
            city = input("City: ")
            date = input("date: ")
            ticket_price = float(input("Ticket Price: "))
            lst.append(create_concert(artist, city, date, ticket_price))
        elif option == "2":
            modify_concert(lst)
        elif option == "3":
            remove_concerts_by_artist(lst)
        elif option == "4":
            remove_concerts_by_price(lst)
        elif option == "5":
            remove_concerts_by_date(lst)
        elif option == "6":
            print_concert_from_city(lst)
        elif option == "7":
            print_concert_from_artist_in_city(lst)
        elif option == "8":
            print_concert_from_artist_lower_price(lst)
        elif option == "9":
            average_ticket_price(lst)
        elif option == "10":
            concerts_per_city(lst)
        elif option == "11":
            print_sorted_concerts_by_date(lst)
        elif option == "12":
            print_concerts_by_date_and_city(lst)
        

run_menu()