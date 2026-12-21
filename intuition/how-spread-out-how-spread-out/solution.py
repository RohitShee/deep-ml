import math
def spread(values):
    mu = float(sum(values))/len(values)
    var = 0
    for value in values :
        var+=(value-mu)**2
    return math.sqrt(var/len(values))