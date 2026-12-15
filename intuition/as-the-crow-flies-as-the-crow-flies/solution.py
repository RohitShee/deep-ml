import math
def distance(a, b):
    dist = 0
    for x,y in zip(a,b) :
        dist+=(x-y)**2
    return math.sqrt(dist)
    pass
