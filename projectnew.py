class TicketBookingSystem:
    def __init__(self, total_seats):
        # Each seat will store booking info (0 = available, else dict with booking details)
        self.seats = [0] * total_seats
        self.total_seats = total_seats

    def display_seats(self):
        print("\nSeat Layout (0 = Available, Booked = Passenger Name)")
        for i in range(self.total_seats):
            if self.seats[i] == 0:
                print(f"Seat {i+1}: Available")
            else:
                booking = self.seats[i]
                print(f"Seat {i+1}: Booked by {booking['Name']} ({booking['Payment']})")
        print()

    def book_ticket(self, seat_numbers, name):
        failed = []
        success = []

        # Choose payment
        print("\nPayment Options:")
        print("1. UPI")
        print("2. Card")
        print("3. Cash at Counter")
        choice = input("Select Payment Method (1-3): ")

        if choice == "1":
            upi = input("Enter UPI ID: ")
            payment_status = "Paid via UPI"
        elif choice == "2":
            card = input("Enter Card Number: ")
            payment_status = "Paid via Card"
        elif choice == "3":
            payment_status = "Cash at Counter"
        else:
            payment_status = "Invalid Payment"

        # Process booking
        for seat_number in seat_numbers:
            if seat_number < 1 or seat_number > self.total_seats:
                failed.append(seat_number)
            elif self.seats[seat_number - 1] != 0:
                failed.append(seat_number)
            else:
                self.seats[seat_number - 1] = {
                    "Name": name,
                    "Payment": payment_status
                }
                success.append(seat_number)

        if success:
            print(f"✅ Seats {success} successfully booked for {name}.")
            print(f"💳 Payment Status: {payment_status}")
        if failed:
            print(f"❌ Could not book seats {failed} (invalid or already booked).")

    def cancel_ticket(self, seat_numbers, name):
        cancelled = []
        not_found = []

        for seat_number in seat_numbers:
            if seat_number < 1 or seat_number > self.total_seats:
                not_found.append(seat_number)
            elif self.seats[seat_number - 1] == 0:
                not_found.append(seat_number)
            else:
                booking = self.seats[seat_number - 1]
                if booking["Name"] == name:  # Only the same person can cancel
                    self.seats[seat_number - 1] = 0
                    cancelled.append(seat_number)
                else:
                    not_found.append(seat_number)

        if cancelled:
            print(f"✅ Seats {cancelled} booking cancelled by {name}.")
        if not_found:
            print(f"⚠ Seats {not_found} could not be cancelled (invalid or not booked by you).")


# -------- Main Program --------
print("🎟 Welcome to Ticket Booking System 🎟")
system = TicketBookingSystem(10)  # 10 seats

while True:
    print("\n1. View Seats")
    print("2. Book Ticket(s)")
    print("3. Cancel Ticket(s)")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        system.display_seats()
    elif choice == 2:
        name = input("Enter your name: ")
        seats_input = input("Enter seat numbers to book (comma separated): ")
        seat_numbers = [int(x) for x in seats_input.split(",")]
        system.book_ticket(seat_numbers, name)
    elif choice == 3:
        name = input("Enter your name: ")
        seats_input = input("Enter seat numbers to cancel (comma separated): ")
        seat_numbers = [int(x) for x in seats_input.split(",")]
        system.cancel_ticket(seat_numbers, name)
    elif choice == 4:
        print("🙏 Thank you for using the Ticket Booking System!")
        break
    else:
        print("❌ Invalid choice, try again.")