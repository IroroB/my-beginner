def apply_discount(price,discount):
    if not isinstance(price,(int,float)):
        print("The price should be a number")
        return 
    if not isinstance(discount,(int,float)):
        print("The discount should be a number")
        return
    if price <= 0:
        print("The price should be greater than 0")
        return
    if discount < 0 or discount > 100:
        print("The discount should be between 0 and 100")
        return

    discount_amount = price * (discount/100)
    final_price = price - discount_amount
    
    return final_price
        

apple = apply_discount(100, 20) 
print(apple)

numbers = [1, 2, 3, 4, 5]
result = [( i, 'Even') if i % 2 == 0 else (i, 'Odd') for i in numbers]
print(result)
