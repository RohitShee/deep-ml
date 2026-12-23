def chance_both(log):
    # log: a list of days, each [first_green, second_green]: 1 if that light was green that day, 0 if not
    # return the chance that both lights are green on a day
    event = 0
    for data in log :
        if data[0]==1 and data[1]==1 :
            event+=1
    return event/len(log)
