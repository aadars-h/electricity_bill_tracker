import pandas as pd
import matplotlib.pyplot as plt
import os

class Electricitybilltracker:
    def __init__(self):
        self.file = "electricity_bill.csv"

    def add_bill(self):
        month = input("Enter the month (e.g., Jan, Feb): ").capitalize()
        try:
            amount = float(input("Enter the bill amount: "))
        except ValueError:
            print("Invalid amount! Please enter a number.")
            return

        if os.path.exists(self.file):
            df = pd.read_csv(self.file)
        else:
            df = pd.DataFrame(columns=["Month", "Amount"])

        df = pd.concat([df, pd.DataFrame({"Month": [month], "Amount": [amount]})], ignore_index=True)
        df.to_csv(self.file, index=False)
        print("Bill added ")

    def view_bills(self):
        if not os.path.exists(self.file):
            print("No bills recorded ")
            return
        df = pd.read_csv(self.file)
        print("\nElectricity Bills:", df)

    def plot_bills(self):
        if not os.path.exists(self.file):
            print("No bills recorded yet.")
            return
        df = pd.read_csv(self.file)
        plt.bar(df["Month"], df["Amount"], color="skyblue")
        plt.title("Electricity Bill Tracker")
        plt.xlabel("Month")
        plt.ylabel("Amount (₹)")
        plt.show()

tracker = Electricitybilltracker()

while True:
    print("\n--- Electricity Bill Tracker ---")
    print("1. Add Bill")
    print("2. View Bills")
    print("3. Plot Bills")
    print("4. Exit")

    choice = input("Enter choice: ")
    if choice == "1":
        tracker.add_bill()
    elif choice == "2":
        tracker.view_bills()
    elif choice == "3":
        tracker.plot_bills()
    elif choice == "4":
        break
    else:
        print("Invalid choice")

