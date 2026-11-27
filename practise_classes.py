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

# 2) E-Commerce Dynamic Bill Geneator
def calculate_order_total(subtotal,*extra_fees,discount_pct = 0):
    fees = 0
    for ext_fees in extra_fees:
        fees += ext_fees
    subtotal_fees = subtotal+fees
    Total = (subtotal_fees) - (subtotal_fees*discount_pct/100)
    return Total

Order_1 = calculate_order_total(1200,50,30,20)
print(f"Order 1 Total: Rs{Order_1}")

Order_2 = calculate_order_total(2500,100,50,discount_pct=15)
print(f"Order 2 Toatl: Rs{Order_2}")