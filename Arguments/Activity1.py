def total_calc(bill_amount, tip_percent):
    tip_amount = bill_amount * (tip_percent/100)
    total_amount = bill_amount + tip_amount
    print(total_amount)
tip_percent = int(input("Enter tip percent: "))
bill_amount = int(input("Enter bill amount: "))
total_calc(bill_amount, tip_percent)