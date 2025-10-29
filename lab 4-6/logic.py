from datetime import datetime

def create_concert(artist, city, date_str, ticket_price):
    """
    Creates a concert dictionary.
    - artist (str)
    - city (str)
    - date_str (str) in "DD/MM/YYYY" format
    - ticket_price (float)
    Returns the concert dictionary.
    """
    return {"artist": artist, "city": city, "date": date_str, "ticket_price": ticket_price}

def modify_concert(concert_list, artist, city, new_date_str, new_price):
    """
    Finds a concert by artist and city and modifies its date and price.
    Returns True if modified, False if not found.
    """
    for concert in concert_list:
        if concert["artist"] == artist and concert["city"] == city:
            concert["date"] = new_date_str
            concert["ticket_price"] = new_price
            return True
    return False

def remove_concerts_by_artist(concert_list, artist):
    """
    Removes all concerts by a given artist.
    Returns the number of concerts removed.
    """
    initial_len = len(concert_list)
    i = len(concert_list) - 1
    while i >= 0:
        if concert_list[i]["artist"] == artist:
            del concert_list[i]
        i -= 1
    return initial_len - len(concert_list)

def remove_concerts_in_price_range(concert_list, lower_bound, upper_bound):
    """
    Removes concerts with ticket prices within [lower, upper]range.
    Returns the number of concerts removed.
    """
    initial_len = len(concert_list)
    i = len(concert_list) - 1
    while i >= 0:
        price = concert_list[i]["ticket_price"]
        if lower_bound <= price <= upper_bound:
            del concert_list[i]
        i -= 1
    return initial_len - len(concert_list)

def remove_concerts_in_date_range(concert_list, start_date_str, end_date_str):
    """
    Removes concerts within a given date range.
    Returns the number of concerts removed.
    """
    start_date = datetime.strptime(start_date_str, "%d/%m/%Y")
    end_date = datetime.strptime(end_date_str, "%d/%m/%Y")
    
    initial_len = len(concert_list)
    i = len(concert_list) - 1
    while i >= 0:
        concert_date = datetime.strptime(concert_list[i]["date"], "%d/%m/%Y")
        if start_date <= concert_date <= end_date:
            del concert_list[i]
        i -= 1
    return initial_len - len(concert_list)

def get_concerts_by_city(concert_list, city):
    """ Returns a list of concerts in a given city. """
    return [c for c in concert_list if c["city"] == city]

def get_concerts_by_artist_and_city(concert_list, artist, city):
    """ Returns a list of concerts by a given artist in a given city. """
    return [c for c in concert_list if c["artist"] == artist and c["city"] == city]

def get_concerts_by_artist_with_price_lower_than(concert_list, artist, price):
    """ Returns a list of concerts by an artist with price lower than a value. """
    return [c for c in concert_list if c["artist"] == artist and c["ticket_price"] < price]

def calculate_average_ticket_price_for_artist(concert_list, artist):
    """
    Calculates the average ticket price for a given artist.
    Returns the average (float) or None if artist has no concerts.
    """
    artist_concerts = [c["ticket_price"] for c in concert_list if c["artist"] == artist]
    if not artist_concerts:
        return None
    return sum(artist_concerts) / len(artist_concerts)

def count_concerts_per_city(concert_list):
    """
    Counts the number of concerts in each city.
    Returns a dictionary like {'city_name': count, ...}.
    """
    city_counts = {}
    for concert in concert_list:
        city = concert["city"]
        city_counts[city] = city_counts.get(city, 0) + 1
    return city_counts

def get_sorted_concerts_in_date_range(concert_list, start_date_str, end_date_str):
    """
    Finds concerts within a date range and returns them sorted by price.
    - Raises ValueError if date format is incorrect.
    - Returns a new, sorted list of matching concerts.
    """
    start_date = datetime.strptime(start_date_str, "%d/%m/%Y")
    end_date = datetime.strptime(end_date_str, "%d/%m/%Y")
    
    found_concerts = []
    for concert in concert_list:
        try:
            concert_date = datetime.strptime(concert["date"], "%d/%m/%Y")
            if start_date <= concert_date <= end_date:
                found_concerts.append(concert)
        except ValueError:
            continue
            
    return sorted(found_concerts, key=lambda c: c['ticket_price'])


def get_concerts_in_date_range_and_city(concert_list, start_date_str, end_date_str, city):
    """
    Finds concerts within a date range and in a specific city.
    - Raises ValueError if date format is incorrect.
    - Returns a new list of matching concerts.
    """
    start_date = datetime.strptime(start_date_str, "%d/%m/%Y")
    end_date = datetime.strptime(end_date_str, "%d/%m/%Y")
    
    found_concerts = []
    for concert in concert_list:
        city_matches = concert["city"].lower() == city.lower() 
        if city_matches:
            try:
                concert_date = datetime.strptime(concert["date"], "%d/%m/%Y")
                if start_date <= concert_date <= end_date:
                    found_concerts.append(concert)
            except ValueError:
                continue
    return found_concerts