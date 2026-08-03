# Display the weather menu
print("Weather Menu:")
print("1. Check Temperature")
print("2. Check Humidity")
print("3. Check Wind Speed")
print("4. Check Rainfall")
print("5. Exit")

# Capture the user's menu selection
choice = input("Enter your choice (1-5): ")

# Respond based on the user's selection
if choice == "1":
    temperature = int(input("Enter the current temperature in °C: "))

    if temperature < 5:
        print("It's freezing - bundle up!")
    elif temperature < 15:
        print("It's cold - wear a jacket!")
    elif temperature < 25:
        print("It's warm - enjoy the day!")
    elif temperature < 35:
        print("It's hot - stay cool!")
    else:
        print("It's extremely hot - stay hydrated!")

elif choice == "2":
    humidity = int(input("Enter the humidity percentage: "))

    if humidity < 30:
        print("The air is very dry.")
    elif humidity < 60:
        print("The humidity level is comfortable.")
    elif humidity < 80:
        print("It is quite humid today.")
    else:
        print("The humidity is very high.")

elif choice == "3":
    wind_speed = float(input("Enter the wind speed in km/h: "))

    if wind_speed < 10:
        print("There is very little wind.")
    elif wind_speed < 30:
        print("It is moderately windy.")
    elif wind_speed < 60:
        print("It is very windy.")
    else:
        print("Strong winds detected - stay indoors if possible.")

elif choice == "4":
    rainfall = float(input("Enter the rainfall amount in millimetres: "))

    if rainfall == 0:
        print("There is no rainfall.")
    elif rainfall < 10:
        print("There is light rainfall.")
    elif rainfall < 30:
        print("There is moderate rainfall.")
    else:
        print("There is heavy rainfall - take an umbrella!")

elif choice == "5":
    print("Exiting the weather program.")

else:
    print("Invalid choice. Please select an option from 1 to 5.")