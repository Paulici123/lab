from logic import *
from tests import run_all_tests


def print_concert_list(concerts):
    """ A generic function to print a list of concerts nicely. """
    if not concerts:
        print("No concerts found matching the criteria.")
        return
    for c in concerts:
        print(f"- Artist: {c['artist']}, City: {c['city']}, Date: {c['date']}, Price: ${c['ticket_price']:.2f}")

def ui_add_concert(concert_list):
    artist = input("Artist: ")
    city = input("City: ")
    date = input("Date (DD/MM/YYYY): ")
    try:
        ticket_price = float(input("Ticket Price: "))
        new_concert = create_concert(artist, city, date, ticket_price)
        concert_list.append(new_concert)
        print("Concert added successfully!")
    except ValueError:
        print("Invalid price. Please enter a number.")
    return concert_list

def ui_modify_concert(concert_list):
    artist = input("Enter the artist of the concert to modify: ")
    city = input("Enter the city of the concert to modify: ")
    new_date = input("Enter new date (DD/MM/YYYY): ")
    try:
        new_price = float(input("Enter new price: "))
        if modify_concert(concert_list, artist, city, new_date, new_price):
            print("Concert modified successfully!")
        else:
            print("Concert not found.")
    except ValueError:
        print("Invalid price. Please enter a number.")
    return concert_list

def ui_remove_by_artist(concert_list):
    artist = input("Artist to delete all concerts for: ")
    count_removed = remove_concerts_by_artist(concert_list, artist)
    if count_removed > 0:
        print(f"Removed {count_removed} concert(s) by {artist}.")
    else:
        print(f"No concerts found for artist {artist}.")
    return concert_list

def ui_remove_in_price_range(concert_list):
    try:
        lower = float(input("Enter lower price bound: "))
        upper = float(input("Enter upper price bound: "))
        count_removed = remove_concerts_in_price_range(concert_list, lower, upper)
        if count_removed > 0:
            print(f"Removed {count_removed} concert(s) in the price range ${lower:.2f} - ${upper:.2f}.")
        else:
            print("No concerts found in that price range.")
    except ValueError:
        print("Invalid price. Please enter a number.")
    return concert_list

def ui_remove_in_date_range(concert_list):
    start_date_str = input("Enter start date (DD/MM/YYYY) to remove from: ")
    end_date_str = input("Enter end date (DD/MM/YYYY) to remove to: ")
    try:
        count_removed = remove_concerts_in_date_range(concert_list, start_date_str, end_date_str)
        if count_removed > 0:
            print(f"Removed {count_removed} concert(s) between {start_date_str} and {end_date_str}.")
        else:
            print("No concerts found in that date range.")
    except ValueError:
        print("Error: Invalid date format. Please use DD/MM/YYYY.")
    return concert_list

def ui_show_by_city(concert_list):
    city = input("Enter city to search for: ")
    results = get_concerts_by_city(concert_list, city)
    print(f"\n--- Concerts in {city} ---")
    print_concert_list(results)

def ui_show_by_artist_and_city(concert_list):
    artist = input("Enter artist: ")
    city = input("Enter city: ")
    results = get_concerts_by_artist_and_city(concert_list, artist, city)
    print(f"\n--- Concerts by {artist} in {city} ---")
    print_concert_list(results)

def ui_show_by_artist_with_price_lower_than(concert_list):
    artist = input("Enter artist: ")
    try:
        price = float(input("Enter maximum price: "))
        results = get_concerts_by_artist_with_price_lower_than(concert_list, artist, price)
        print(f"\n--- Concerts by {artist} cheaper than ${price:.2f} ---")
        print_concert_list(results)
    except ValueError:
        print("Invalid price. Please enter a number.")

def ui_show_average_price(concert_list):
    artist = input("Enter artist to calculate average price for: ")
    average = calculate_average_ticket_price_for_artist(concert_list, artist)
    if average is None:
        print(f"No concerts found for artist {artist}.")
    else:
        print(f"Average ticket price for {artist}: ${average:.2f}")

def ui_show_concerts_per_city(concert_list):
    city_counts = count_concerts_per_city(concert_list)
    if not city_counts:
        print("No concerts in the list.")
        return
    print("--- Concerts per City ---")
    for city, count in city_counts.items():
        print(f"{city}: {count} concert(s)")

def ui_show_sorted_concerts_by_date(concert_list):
    start_date_str = input("Enter start date (DD/MM/YYYY): ")
    end_date_str = input("Enter end date (DD/MM/YYYY): ")
    try:
        sorted_results = get_sorted_concerts_in_date_range(concert_list, start_date_str, end_date_str)
        print(f"\n--- Concerts from {start_date_str} to {end_date_str} (Sorted by Price) ---")
        print_concert_list(sorted_results)
    except ValueError:
        print("Error: Invalid date format. Please use DD/MM/YYYY.")

def ui_show_concerts_by_date_and_city(concert_list):
    start_date_str = input("Enter start date (DD/MM/YYYY): ")
    end_date_str = input("Enter end date (DD/MM/YYYY): ")
    city = input("Enter city: ")
    try:
        results = get_concerts_in_date_range_and_city(concert_list, start_date_str, end_date_str, city)
        print(f"\n--- Concerts in {city} from {start_date_str} to {end_date_str} ---")
        print_concert_list(results)
    except ValueError:
        print("Error: Invalid date format. Please use DD/MM/YYYY.")

def print_menu():
    print("\n--- Concert Manager ---")
    print("-- Modify Data --")
    print("1. Add new concert")
    print("2. Modify an existing concert")
    print("3. Delete all concerts for an artist")
    print("4. Delete concerts in a price range")
    print("5. Delete concerts in a date range")
    print("\n-- View Data --")
    print("6. Show concerts by city")
    print("7. Show concerts by artist and city")
    print("8. Show concerts by artist cheaper than a price")
    print("9. Show concerts in date range (sorted by price)")
    print("10. Show concerts in date range and city")
    print("11. Show average ticket price for an artist")
    print("12. Show number of concerts per city")
    print("\n-- System --")
    print("T. Run all tests")
    print("X. Exit")

def run_menu():
    concerts = [
        create_concert("Metallica", "Berlin", "20/11/2025", 100.0),
        create_concert("Rammstein", "Munich", "10/12/2025", 120.0),
        create_concert("Metallica", "Vienna", "22/11/2025", 150.0),
        create_concert("Taylor Swift", "Paris", "05/06/2024", 180.50),
        create_concert("Ed Sheeran", "Paris", "15/07/2024", 95.00)
    ]

    while True:
        print_menu()
        option = input("Enter option: ").strip().upper()

        if option == "X":
            break
        elif option == "T":
            try:
                run_all_tests()
            except AssertionError as e:
                print(f"A test failed: {e}")
        elif option == "1":
            concerts = ui_add_concert(concerts)
        elif option == "2":
            concerts = ui_modify_concert(concerts)
        elif option == "3":
            concerts = ui_remove_by_artist(concerts)
        elif option == "4":
            concerts = ui_remove_in_price_range(concerts)
        elif option == "5":
            concerts = ui_remove_in_date_range(concerts)
        elif option == "6":
            ui_show_by_city(concerts)
        elif option == "7":
            ui_show_by_artist_and_city(concerts)
        elif option == "8":
            ui_show_by_artist_with_price_lower_than(concerts)
        elif option == "9":
            ui_show_sorted_concerts_by_date(concerts)
        elif option == "10":
            ui_show_concerts_by_date_and_city(concerts)
        elif option == "11":
            ui_show_average_price(concerts)
        elif option == "12":
            ui_show_concerts_per_city(concerts)
        else:
            print("Invalid option.")

if __name__ == "__main__":
    run_menu()