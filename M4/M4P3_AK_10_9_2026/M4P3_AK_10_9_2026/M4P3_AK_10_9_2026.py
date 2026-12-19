#M4P3 Meal Tip Calc


#Input
meal_total = float(input("Enter total for meal: "))

#Process
tip15 = meal_total * 0.15
total15 = meal_total + tip15

tip18 = meal_total * 0.18
total18 = meal_total + tip18

tip20 = meal_total * 0.20
total20 = meal_total + tip20

#Output 15%
print()
print("With 15% Tip:")
print()
print("Total:          ", f"${meal_total:.2f}")  #.rjust(10)
print("Tip:            ", f"${tip15:.2f}")
print("Total with Tip: ", f"${total15:.2f}")

#Output 18%
print()
print("With 18% Tip:")
print()
print("Total:          ", f"${meal_total:.2f}")
print("Tip:            ", f"${tip18:.2f}")
print("Total with Tip: ", f"${total18:.2f}")

#Output 20%
print()
print("With 20% Tip:")
print()
print("Total:          ", f"${meal_total:.2f}")
print("Tip:            ", f"${tip20:.2f}")
print("Total with Tip: ", f"${total20:.2f}") #ctrl c v


#Cant tell if print feels better than cout <<
#might have to make this one on my phone