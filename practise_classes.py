# 1) Toll plaza vehicle classifier
vehicles = ['car', 'truck', 'bike', 'bus', 'auto']
for vehicle in vehicles:
    vehicle.lower()
    if vehicle == 'car':
        print(f"\n{vehicle.title()} uses Fastlane and you have to pay Rs80/-")
        
    elif vehicle == 'bike':
        print(f"{vehicle.title()} uses Two Wheeler lane and you have to pay Rs30/-")

    elif vehicle == 'auto':
            print(f"{vehicle.title()} uses Three Wheeler lane and you have to pay Rs30/-")

    else:
        print(f"{vehicle.title()} uses Heavy Vehicle Lane and you have to pay Rs150/-")

print("\n")

