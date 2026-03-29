def deliv_per_week_capital():
    # estimating the fraction of the products bought in capital region
    capital_population = 695526 + 326280 + 253314
    other_population = 263526 + 217556 + 209809
    population = capital_population + other_population
    frac_capital_pop = capital_population / population

    #calculating the revenue in one week in capital region
    revenue = 3300000
    capital_revenue_week = frac_capital_pop * (revenue / 54)

    #estimated amount of deliveries in one week in capital region
    sofas = (10, 1200) #number of sold sofas and price of one sofa
    lamps = (15, 400)
    carpets = (10, 200)
    other_sales = capital_revenue_week - (sofas[0]*sofas[1] + lamps[0]*lamps[1] + carpets[0]*carpets[1])
    others = (other_sales / 100, 100)

    sales_num = sofas[0] + lamps[0] + carpets[0] + others[0]
    post_delivery = 15
    pickup = 18
    deliveries = sales_num - (post_delivery + pickup)

    return deliveries

# delivery numbers on the concentrated days
deliv_con = deliv_per_week_capital() * 0.8 / 3

# delivery numbers on other days
deliv_wed = deliv_per_week_capital() * 0.2 * 0.1
deliv_fri = deliv_per_week_capital() * 0.2 * 0.2
deliv_weekend = deliv_per_week_capital() * 0.2 * 0.7


# current deliveries to be done on each day to area1
deliv_area1 = [7, 9, 4, 12, 10, 1, 0]


#returns the delivery cost for the order on concentrated days
#consideres the size of the whole order, cost of the order and
# number of other deliveries to the area on the same day
def delcost_conc(size: str, cost: float, deliveries: int):
    if size == "s":
        if deliveries < 8:
            if cost < 50:
                return 2
            elif cost < 150:
                return 4
            elif cost < 500:
                return 4
            else:
                return 5
        else:
            return 0

    elif size == "m":
        if deliveries < 8:
            if cost < 50:
                return 2.5
            elif cost < 150:
                return 3.5
            elif cost < 500:
                return 4.5
            else:
                return 5.5
        else:
            return 2
    else:
        if deliveries < 8:
            if cost < 50:
                return 5
            elif cost < 150:
                return 8
            elif cost < 500:
                return 13
            else:
                return 20
        else:
            if cost < 50:
                return 2.5
            elif cost < 150:
                return 4
            elif cost < 500:
                return 6.5
            else:
                return 10

#returns the delivery cost for the order on other days
#consideres the size of the whole order, cost of the order and
# number of other deliveries to the area on the same day
def delcost_other(size: str, cost: float, deliveries: int):
    if size == "s":
        if deliveries < 10:
            if cost < 50:
                return 5
            elif cost < 150:
                return 8
            elif cost < 500:
                return 8
            else:
                return 10
        else:
            return 0

    elif size == "m":
        if deliveries < 10:
            if cost < 50:
                return 6
            elif cost < 150:
                return 7
            elif cost < 500:
                return 10
            else:
                return 12
        else:
            return 2
    else:
        if deliveries < 10:
            if cost < 50:
                return 10
            elif cost < 150:
                return 16
            elif cost < 500:
                return 25
            else:
                return 40
        else:
            if cost < 50:
                return 2.5
            elif cost < 150:
                return 4
            elif cost < 500:
                return 6.5
            else:
                return 10


def route_cost(route_length: int):
    #the cost of delivery per kilometer
    deliv_fee_km = 1.5
    return route_length * deliv_fee_km

#returns the delivery costs for each weekday for the customer to choose
#would also take the postal code as a parameter and then
# check the deliveries for that area
#currently uses delivery data for one imaginary area1
def choose_delcost(size: str, cost: float):
    mon = delcost_conc(size, cost, deliv_area1[0])
    tue = delcost_conc(size, cost, deliv_area1[1])
    wed = delcost_other(size, cost, deliv_area1[2])
    thu = delcost_conc(size, cost, deliv_area1[3])
    fri = delcost_other(size, cost, deliv_area1[4])
    sat = delcost_other(size, cost, deliv_area1[5])
    sun = delcost_other(size, cost, deliv_area1[6])

    return (mon, tue, wed, thu, fri, sat, sun)

print(choose_delcost("l", 160))