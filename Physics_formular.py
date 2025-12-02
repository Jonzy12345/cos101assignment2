print("Choose a formula to calculate:")
print("1. Force (F = m * a)")
print("2. Kinetic Energy (KE = 0.5 * m * v^2)")
print("3. Ohm's Law (V = I * R)")
print("4. Potential Energy (PE = m * g * h)")
print("5. Wave Speed (v = f * λ)")

choice = input("Enter 1, 2, 3, 4, or 5: ")

#1. Force
if choice == "1":
    mass = float(input("Enter mass (kg): "))
    acceleration = float(input("Enter acceleration (m/s^2): "))
    force = mass * acceleration
    print(f"Force (F) = {force} N")

# 2. Kinetic Energy
elif choice == "2":
    mass = float(input("Enter mass (kg): "))
    velocity = float(input("Enter velocity (m/s): "))
    ke = 0.5 * mass * velocity**2
    print(f"Kinetic Energy (KE) = {ke} J")

# 3. Ohm's Law
elif choice == "3":
    current = float(input("Enter current (A): "))
    resistance = float(input("Enter resistance (Ω): "))
    voltage = current * resistance
    print(f"Voltage (V) = {voltage} V")

# 4. Potential Energy
elif choice == "4":
    mass = float(input("Enter mass (kg): "))
    height = float(input("Enter height (m): "))
    g = 9.81
    pe = mass * g * height
    print(f"Potential Energy (PE) = {pe} J")

# 5. Wave Speed
elif choice == "5":
    frequency = float(input("Enter frequency (Hz): "))
    wavelength = float(input("Enter wavelength (m): "))
    wave_speed = frequency * wavelength
    print(f"Wave Speed = {wave_speed} m/s")

else:
    print("Invalid choice! Please enter a number between 1 and 5.")
