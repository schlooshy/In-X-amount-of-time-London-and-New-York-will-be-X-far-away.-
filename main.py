while True:

    time = input("How far into the future do you want to see the distance between New York and London? (years): ")

    try:
        time = float(time)

    except ValueError:
        print("Invalid input!")
        continue

    distance = 3*time+556700000

    distancem = distance/1000+5567000
    distancekm = distance/100000

    print(f"In {time} years, New York and London will be {distance} centimetres away from each other, {distancem} meters away from each other and {distancekm} kilometres away from each other.")
