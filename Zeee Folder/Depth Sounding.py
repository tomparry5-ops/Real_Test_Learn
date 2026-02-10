
import math
def valuecollect(value,destination):
    depthsoundinglist = 2
    for value in depthsoundinglist:
        destination.append(value)

depthVAL = 50
def rudderturn(angle = None, goalbearing = None): #commits a predetermined turn of angle and time DOES NOT HOLD COURSE
    pass
def depthalarm(Draught):
    alarmbool = False 
    if depthVAL <= Draught + 30:
        print("Low Depth Alarm"); # add some sort of screeching if possible
    pass
global bearing
def wayfinder(lat1, long1, lat2, long2): #takes lat and long coords and converts to the current bearing boaty is moving
    latDIFF = lat2 - lat1 ; longDIFF = long2 - long1 
    bearing = math.atan(latDIFF/longDIFF)
    print(bearing)
    return bearing
    
wayfinder(51, 10, 6, 20)
              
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

#if depthBailBOOL == True:
def bearing360_TEST(bearing):
    if 0 <= bearing <= 360:
        return bearing 
    else:
        print("bearing out of normal range")

def wayfinder_TEST(coordlist):

coordlist = lat1, lat2, long1, long2





# outputs -> rudder angle , sail trim angle 
#inputs -> depth sounding, wind angle (to boat), eventually GPS