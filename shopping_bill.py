



print("=====================================")
print("       SHOPPING BILL CALCULATOR      ")
print("=====================================")




customer_name = input("Enter customer name: ")
product_name = input("Enter product name: ")
product_price = float(input("Enter product price: "))
quantity = int(input("Enter quantity: "))



subtotal = product_price * quantity
discount_percentage = 0



if subtotal <= 1000:
    discount_percentage = 0
elif subtotal > 1000 and subtotal <= 2999.99:
    discount_percentage = 10
elif subtotal >= 3000 and subtotal  <= 4999.99:
    discount_percentage = 15
elif subtotal >= 5000 and subtotal <= 9999.99:
    discount_percentage = 20
else:
    discount_percentage = 25


discount_amount = subtotal * (discount_percentage / 100)
taxable_amount = subtotal - discount_amount
tax_percentage = 5
tax_amount = taxable_amount * (tax_percentage / 100)
final_amount = taxable_amount + tax_amount



print("=====================================")
print("            SHOPPING BILL            ")
print("=====================================")

print("Customer : ", customer_name)
print("Product : ", product_name)
print("Unit Price : ", product_price)
print("Quantity : ", quantity)

print("-------------------------------------")
print("Subtotal: ", subtotal)
print("Discount Percentage: ", discount_percentage, "%")
print("Discount Amount: ", discount_amount)
print("Taxable Amount: ", taxable_amount)
print("Tax Percentage: ", tax_percentage, "%")
print("Tax Amount: ", tax_amount)
print("-------------------------------------")

print("Final Amount: ", final_amount)

print("=====================================")
print("Thank you for shopping!")
print("=====================================")
