# Lab 03 Exercise 2: Subway Station Hop Counter
def find_station(stations, name):
    for i in range (len(stations)):
        if stations [i] == name:
          return i
    return -1

def count_stops( stations, starting_stations, ending_stations):
   start = find_station(stations, starting_stations)
   end = find_station(stations, ending_stations)
   if start == -1 or end == -1:
      return -1
   return ( end - start)