
temperature = int(input("Enter temperature: "))
light = int(input("Enter light intensity (0-100): "))
motion = input("Is motion detected? (yes/no): ")

if temperature > 30:
    print("Action: Turn ON Air Conditioner")
else:
    print("Action: Temperature is normal")

if light < 40:
    print("Action: Turn ON Lights")
else:
    print("Action: Lights are sufficient")

if motion == "yes":
    print("Action: Motion detected - Security system ON")
else:
    print("Action: No motion detected")
