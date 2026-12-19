# M4P2 Stock Value + or -

#copy
#Float = float(input("Enter ___: "))

#Input
purchase_price = float(input("Enter purchase price per share: "))
current_price = float(input("Enter current stock price: "))
quantity = float(input("Enter quantity of stock: "))

#Process
stock_value = (current_price - purchase_price) * quantity

#Output
print("Stock Value Increase or Decrease:", f"${stock_value:.2f}")


#Feels close to M3P1