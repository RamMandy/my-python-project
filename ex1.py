price_of_house = 10000000
has_good_credit = True
down_payment1 = int(price_of_house) * 0.1
down_payment2 = int(price_of_house) * 0.2


if has_good_credit:
    print("Your payment should be " + str(down_payment1))
else:
    print("Your payment should be " + str(down_payment2))