def process_coordinates(coordinates):
    x, y = coordinates
    coordinates_rev = coordinates[::-1]

    a = 10
    b = 20
    a, b = b, a

    count_10 = coordinates.count(10)
    index_20 = coordinates.index(20)

    return x, y, coordinates_rev, count_10, index_20

coordinates = (10, 20)
print(process_coordinates(coordinates))