from logic import *

def run_all_tests():
    """ Runs all test functions. """
    test_create_concert()
    test_modify_concert()
    test_remove_concerts_by_artist()
    test_remove_concerts_in_price_range()
    test_remove_concerts_in_date_range()
    test_get_concerts_by_city()
    test_get_concerts_by_artist_and_city()
    test_get_concerts_by_artist_with_price_lower_than()
    test_calculate_average_ticket_price_for_artist()
    test_count_concerts_per_city()
    test_get_sorted_concerts_in_date_range()
    test_get_concerts_in_date_range_and_city()
    print("All tests passed!")


def test_create_concert():
    concert = create_concert("Metallica", "Berlin", "20/11/2025", 99.50)
    assert concert["artist"] == "Metallica"
    assert concert["city"] == "Berlin"
    assert concert["date"] == "20/11/2025"
    assert concert["ticket_price"] == 99.50

def test_modify_concert():
    concerts = [create_concert("Metallica", "Berlin", "20/11/2025", 100.0)]
    modified = modify_concert(concerts, "Metallica", "Berlin", "25/12/2026", 110.50)
    assert modified is True
    assert len(concerts) == 1
    assert concerts[0]["date"] == "25/12/2026"
    assert concerts[0]["ticket_price"] == 110.50
    not_modified = modify_concert(concerts, "U2", "Dublin", "01/01/2027", 99.0)
    assert not_modified is False
    assert concerts[0]["date"] == "25/12/2026"

def test_remove_concerts_by_artist():
    concerts = [
        create_concert("Metallica", "Berlin", "20/11/2025", 100.0),
        create_concert("Rammstein", "Munich", "10/12/2025", 120.0),
        create_concert("Metallica", "Vienna", "22/11/2025", 150.0)
    ]
    count_removed = remove_concerts_by_artist(concerts, "Metallica")
    assert count_removed == 2
    assert len(concerts) == 1
    assert concerts[0]["artist"] == "Rammstein"

def test_remove_concerts_in_price_range():
    concerts = [
        create_concert("A", "City", "01/01/2025", 50.0),
        create_concert("B", "City", "01/01/2025", 75.0),   
        create_concert("C", "City", "01/01/2025", 100.0),  
        create_concert("D", "City", "01/01/2025", 49.99) 
    ]
    removed_count = remove_concerts_in_price_range(concerts, 50.0, 80.0)
    assert removed_count == 2
    assert len(concerts) == 2
    artists_left = {c['artist'] for c in concerts}
    assert 'C' in artists_left
    assert 'D' in artists_left

def test_remove_concerts_in_date_range():
    concerts = [
        create_concert("A", "City", "01/01/2025", 100.0),
        create_concert("B", "City", "15/06/2025", 100.0),
        create_concert("C", "City", "30/12/2025", 100.0),
        create_concert("D", "City", "01/01/2026", 100.0)
    ]
    removed_count = remove_concerts_in_date_range(concerts, "01/02/2025", "31/12/2025")
    assert removed_count == 2
    assert len(concerts) == 2
    artists_left = {c['artist'] for c in concerts}
    assert 'A' in artists_left
    assert 'D' in artists_left

def test_get_concerts_by_city():
    concerts = [
        create_concert("A", "Berlin", "01/01/2025", 50.0),
        create_concert("B", "Paris", "02/01/2025", 60.0),
        create_concert("C", "Berlin", "03/01/2025", 70.0),
    ]
    berlin_concerts = get_concerts_by_city(concerts, "Berlin")
    assert len(berlin_concerts) == 2
    artists_found = {c['artist'] for c in berlin_concerts}
    assert 'A' in artists_found and 'C' in artists_found

    london_concerts = get_concerts_by_city(concerts, "London")
    assert len(london_concerts) == 0

def test_get_concerts_by_artist_and_city():
    concerts = [
        create_concert("A", "Berlin", "01/01/2025", 50.0),
        create_concert("B", "Paris", "02/01/2025", 60.0),
        create_concert("A", "Paris", "03/01/2025", 70.0),
    ]
    results = get_concerts_by_artist_and_city(concerts, "A", "Paris")
    assert len(results) == 1
    assert results[0]['city'] == 'Paris'
    assert results[0]['artist'] == 'A'

def test_get_concerts_by_artist_with_price_lower_than():
    concerts = [
        create_concert("A", "Berlin", "01/01/2025", 50.0),
        create_concert("A", "Paris", "02/01/2025", 99.99),
        create_concert("A", "London", "03/01/2025", 100.0),
        create_concert("B", "Dublin", "04/01/2025", 80.0),
    ]
    results = get_concerts_by_artist_with_price_lower_than(concerts, "A", 100.0)
    assert len(results) == 2
    prices = {c['ticket_price'] for c in results}
    assert 50.0 in prices
    assert 99.99 in prices

def test_calculate_average_ticket_price_for_artist():
    concerts = [
        create_concert("Metallica", "Berlin", "20/11/2025", 100.0),
        create_concert("Rammstein", "Munich", "10/12/2025", 120.0),
        create_concert("Metallica", "Vienna", "22/11/2025", 150.0)
    ]
    avg = calculate_average_ticket_price_for_artist(concerts, "Metallica")
    assert avg == 125.0
    avg = calculate_average_ticket_price_for_artist(concerts, "Rammstein")
    assert avg == 120.0
    avg = calculate_average_ticket_price_for_artist(concerts, "U2")
    assert avg is None

def test_count_concerts_per_city():
    concerts = [
        create_concert("Artist A", "Berlin", "01/01/2025", 50.0),
        create_concert("Artist B", "Paris", "02/01/2025", 60.0),
        create_concert("Artist C", "Berlin", "03/01/2025", 70.0),
    ]
    counts = count_concerts_per_city(concerts)
    assert len(counts) == 2
    assert counts["Berlin"] == 2
    assert counts["Paris"] == 1

def test_get_sorted_concerts_in_date_range():
    concerts = [
        create_concert("A", "City", "10/11/2025", 150.0),
        create_concert("B", "City", "01/01/2025", 100.0),
        create_concert("C", "City", "15/11/2025", 80.0),
        create_concert("D", "City", "20/11/2025", 120.0)
    ]
    results = get_sorted_concerts_in_date_range(concerts, "09/11/2025", "21/11/2025")
    assert len(results) == 3
    assert results[0]['artist'] == 'C'
    assert results[1]['artist'] == 'D'
    assert results[2]['artist'] == 'A'

    empty_results = get_sorted_concerts_in_date_range(concerts, "01/01/2030", "01/01/2031")
    assert len(empty_results) == 0

def test_get_concerts_in_date_range_and_city():
    concerts = [
        create_concert("A", "Berlin", "10/11/2025", 150.0),
        create_concert("B", "Paris", "12/11/2025", 100.0),
        create_concert("C", "Berlin", "15/11/2025", 80.0),
        create_concert("D", "Berlin", "25/12/2025", 120.0)
    ]
    results = get_concerts_in_date_range_and_city(concerts, "09/11/2025", "20/11/2025", "Berlin")
    assert len(results) == 2
    artists_found = {c['artist'] for c in results}
    assert 'A' in artists_found
    assert 'C' in artists_found

if __name__ == '__main__':
    run_all_tests()