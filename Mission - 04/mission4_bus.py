route = "Dhaka -> Chattogram"
total_seats = 40
remaining_seats = 40
ticket_price = 800

total_tickets_sold = 0
total_revenue = 0

print("==========================================")
print("      Eid Special Bus Ticket Counter")
print(f"   Route: {route} | Fare: Tk {ticket_price}")
print(f"   Total Seats: {total_seats}")
print("==========================================")

while True:
    print("\nMenu:")
    print("1. Buy Ticket")
    print("2. Check Available Seats")
    print("3. Today's Sales Summary")
    print("4. Close Counter")

    choice = input("\nEnter your option (1-4): ").strip()

    #Buy Ticket
    if choice == "1":
        if remaining_seats == 0:
            print("Housefull!")
            continue

        ticket_input = input("How many tickets do you need? ").strip()

        #Bonus: Validate input using .isdigit() so "abc" or "-2" won't crash
        if not ticket_input.isdigit():
            print("Invalid ticket count! Please enter a positive number.")
            continue

        tickets = int(ticket_input)

        if tickets <= 0:
            print("Please buy at least 1 ticket!")
            continue

        if tickets > remaining_seats:
            print(f"Sorry, only {remaining_seats} seats left")
            continue

        passenger_input = input(
            "Passenger type (general/student/child or 1/2/3): "
        ).strip().lower()

        if passenger_input == "general" or passenger_input == "1":
            passenger_type = "General"
            discount_percent = 0
        elif passenger_input == "student" or passenger_input == "2":
            passenger_type = "Student"
            discount_percent = 20
        elif passenger_input == "child" or passenger_input == "3":
            passenger_type = "Child"
            discount_percent = 50
        else:
            print("Invalid passenger type! Choose general, student, or child.")
            continue

        #Fare and discount calculation
        base_fare = tickets * ticket_price
        category_discount = (base_fare * discount_percent) // 100
        fare_after_discount = base_fare - category_discount

        #Extra Tk 100 discount for buying 5 or more tickets together
        extra_discount = 0
        if tickets >= 5:
            extra_discount = 100

        final_fare = fare_after_discount - extra_discount

        #Update counter records
        remaining_seats -= tickets
        total_tickets_sold += tickets
        total_revenue += final_fare

        #Print receipt
        print("\n------------ Ticket Receipt ------------")
        print(f"Route          : {route}")
        print(f"Passenger Type : {passenger_type}")
        print(f"Tickets        : {tickets}")
        print(f"Base Fare      : Tk {base_fare}")
        if category_discount > 0:
            print(f"{passenger_type} Discount ({discount_percent}%): -Tk {category_discount}")
        if extra_discount > 0:
            print(f"5+ Tickets Discount : -Tk {extra_discount}")
        print("----------------------------------------")
        print(f"Total Payable  : Tk {final_fare}")
        print(f"Remaining Seats: {remaining_seats}")
        print("----------------------------------------")

        #Check if all seats are sold out
        if remaining_seats == 0:
            print("Housefull!")

    #Check Available Seats
    elif choice == "2":
        print(f"\nRemaining seats: {remaining_seats}")
        if remaining_seats == 0:
            print("Housefull!")

    #Today's Sales Summary
    elif choice == "3":
        print("\n--- Today's Sales Summary ---")
        print(f"Tickets sold: {total_tickets_sold}, Total revenue: Tk {total_revenue}")

    #Close Counter
    elif choice == "4":
        print("\n==========================================")
        print("           Final Daily Summary")
        print("==========================================")
        print(f"Route          : {route}")
        print(f"Tickets Sold   : {total_tickets_sold}")
        print(f"Remaining Seats: {remaining_seats}")
        print(f"Total Revenue  : Tk {total_revenue}")
        print("==========================================")
        print("Counter closed. Thank you!")
        break

    #Invalid menu option
    else:
        print("Please enter a valid option")
