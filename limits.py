def check_capacity(registered ,capacity):
    if registered>= capacity:
        print("Event is Full")
    limit = (registered/capacity)*100
    if limit>=80:#limit equivalance is as per our wish
        print("Warning!venue is almost full.")
    else:
        print("Registration is open")
    return capacity-registered
    