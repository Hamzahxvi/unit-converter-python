#Simple Kilometer to Mile Converter

def convert():
    print("--- Kilometer to Mile Converter ---")
    km = float(input("Enter distance in kilometers: "))
    miles = km * 0.621371
    print(f"{km} km is equal to {round(miles,2)} miles.")

    if __name__ == "__main__":
        convert()
