
# M4P5 Break Even

#copy
#String = string(input("Enter ___: "))
#Float = float(input("Enter ___: "))
#int = int(input("Enter ___: "))
#guess = input("Enter ___: ")

#Input
fixed_costs = float(input("Enter fixed costs: "))
price_per_unit = float(input("Enter price per unit: "))
cost_per_unit = float(input("Enter cost per unit: "))

#Process
break_even = fixed_costs / (price_per_unit - cost_per_unit)

#Output
print("Break-Even Point:", f"{break_even:.2f}", "items")

#"Enter enter enter"