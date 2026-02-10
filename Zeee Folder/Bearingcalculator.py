import math

global bearing
def wayfinder(lat1, long1, lat2, long2): #takes lat and long coords and converts to the current bearing boaty is moving
    latDIFF = lat2 - lat1 ; longDIFF = long2 - long1 
    bearing = math.degrees(math.atan(latDIFF/longDIFF))
    print(bearing)
    return bearing
    

def sectorfinder(lat1,long1, lat2, long2): #checks which sector NE, NW, SE,SW to decide how much to add to tan figure
    if lat1 <= lat2 and long1 >= long2: #NW
        bearing_ADJ = bearing + 270
        return bearing_ADJ
    elif lat1>= lat2 and long1 >= long2: #SW
        bearing_ADJ = bearing + 180
        return bearing_ADJ
    elif lat1>= lat2 and long1<=long2: #SE
        bearing_ADJ = bearing + 90
        return bearing_ADJ 
    else: #NE
        return bearing

def coordin8or(coordinate):
    pass
def bearing360_TEST(bearing):
    if 0 <= bearing <= 360:
        return bearing 
    else:
        print("bearing out of normal range")

wayfinder(1,5,6,6)
wayfinder(1, 9, 8,8)

# TRIG Functions do not work at all for this  usee geographiclib Charles Karney's geodesic library instead for accurate bearing calculations on a sphere.
