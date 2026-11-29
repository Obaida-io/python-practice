distance_mi = 7
is_raining = True
has_bike = True
has_car = False
has_ride_share_app = True

if not distance_mi:
    print(False)
elif distance_mi <= 1:
    if is_raining:
        print(False)   
    else:
        print(True)
elif distance_mi > 1 and distance_mi <= 6:
    if not is_raining:
        if has_bike:
            print(True)
        if not has_bike:
            print(False)
    if is_raining:
        if has_bike:
            print(False)
        else:
            print(False)
elif distance_mi > 6:
    if has_ride_share_app:
        print(True)
    elif has_car:
        print(True)
    else:
        print(False)