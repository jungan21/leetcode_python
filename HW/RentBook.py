money = 300

def rent_book(price, fday, rday):
    pay = 0
    if price >= 100:
        if rday <= 15:
            pay += rday * 5
        else:
            pay += 15 * 5
            pay += (rday - 15) * 3
    elif 50 <= price < 100:
        if rday <= 15:
            pay += rday * 3
        else:
            pay += 15 * 3
            pay += (rday - 15) * 2
    else:
        pay += rday
    if rday > fday:
        pay += (rday - fday)
    pay = min(pay, price)
    return pay


while True:
    try:
        price, fday, rday = map(int, input().split(','))
        if money < price:
            continue
        pay = rent_book(price, fday, rday)
        money -= pay
    except:
        print(money)
        break