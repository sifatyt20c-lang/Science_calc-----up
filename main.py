import math
import os

Green = "\033[92m"
Cyan = "\033[96m"
Yellow = "\033[93m"
Red = "\033[91m"
Reset = "\033[0m"

def basic_math():
    while True:
        print(Green + "\n---Basic Math Mode---" + Reset)
        try:
            a = float(input(Yellow + "Enter your first value : " + Reset))
            b = float(input(Yellow + "Enter your secend value : " + Reset))
        except ValueError:
            print(Red + "Error : Enter valid number ! " + Reset)
            continue

        j = input(Yellow + "Choose (+,-,*,/) or '0' for back " + Reset)
        if j == "0":
            break
        elif j == "+":
            print("Ans :", a + b)
        elif j == "-":
            print("Ans : ", a - b)
        elif j == "*":
            print("Ans :", a * b)
        elif j == "/":
            if b == 0:
                print(Red + "Error 0 !" + Reset)
            else:
                print("Ans :", a / b)
        else:
            print(Red + "Error 404 !" + Reset)

def scientific_math():
    while True:
        print(Green + "\n---Scientific Math Mode---" + Reset)
        print(Cyan + "1. Square Root (sqrt)" + Reset)
        print(Cyan + "2. Power (x^y)" + Reset)
        print(Cyan + "3. Sin (degree)" + Reset)
        print(Cyan + "4. Cos (degree)" + Reset)
        print(Cyan + "5. Log10" + Reset)
        print(Red + "0. Back to Mode Shifter" + Reset)

        ch = input(Yellow + "Select : " + Reset)
        if ch == "0":
            break
        try:
            if ch == "1":
                n = float(input(Yellow + "Number: " + Reset))
                print("Ans :", math.sqrt(n))
            elif ch == "2":
                x = float(input(Yellow + "Base : " + Reset))
                y = float(input(Yellow + "Power : " + Reset))
                print("Ans :", math.pow(x, y))
            elif ch == "3":
                deg = float(input(Yellow + "Angle (deg): " + Reset))
                print("Ans :", round(math.sin(math.radians(deg)), 4))
            elif ch == "4":
                deg = float(input(Yellow + "Angle (deg): " + Reset))
                print("Ans :", round(math.cos(math.radians(deg)), 4))
            elif ch == "5":
                n = float(input(Yellow + "Num : " + Reset))
                print("Ans :", math.log10(n))
            else:
                print(Red + "Invalid !" + Reset)
        except ValueError:
            print(Red + "Error: Invallid!" + Reset)

def physocs_mode():
    while True:
        print(Green + "\n--- Physics Mode ---" + Reset)
        print(Cyan + "1 = Force (F=ma)" + Reset)
        print(Cyan + "2 = Velocity (v=u+at)" + Reset)
        print(Cyan + "3 = Energy (Ek)" + Reset)
        print(Cyan + "4 = Voltage (V=IR)" + Reset)
        print(Red + "0 = Back" + Reset)

        ch = input(Yellow + "Select : " + Reset)
        if ch == "0":
            break

        elif ch == "1":
            m = float(input(Yellow + "Mass : " + Reset))
            a = float(input(Yellow + "Accel: " + Reset))
            print("Ans :", m * a, "N")
        elif ch == "2":
            u = float(input(Yellow + "u : " + Reset))
            a = float(input(Yellow + "a : " + Reset))
            t = float(input(Yellow + "t : " + Reset))
            print("Ans :", u + a * t, "m/s")
        elif ch == "3":
            m = float(input(Yellow + "Mass : " + Reset))
            v = float(input(Yellow + "Vel : " + Reset))
            print("Ans :", 0.5 * m * v * v, "J")
        elif ch == "4":
            i = float(input(Yellow + "Current : " + Reset))
            r = float(input(Yellow + "Resist : " + Reset))
            print("Ans :", i * r, "V")

        else:
            print(Red + "Error 404 !" + Reset)

def chemistry_mode():
    while True:
        print(Green + "\n---Chemistry Mode---" + Reset)
        print(Cyan + "1 = Mole (n=m/M)" + Reset)
        print(Cyan + "2 = Mass (m=n*M)" + Reset)
        print(Cyan + "3 = Concentration (C=n/V)" + Reset)
        print(Cyan + "4 = Density (D=m/V)" + Reset)
        print(Cyan + "5 = Particles (N=n*NA)" + Reset)
        print(Red + "0 = Back to Main Menu" + Reset)

        ch = input(Yellow + "Select : " + Reset)

        if ch == "0":
            break

        try:
            if ch == "1":
                m = float(input(Yellow + "Mass (g): " + Reset))
                M = float(input(Yellow + "Molar Mass: " + Reset))
                if M <= 0:
                    print(Red + "Invalid" + Reset)
                else:
                    print("Ans :", m / M, "mol")

            elif ch == "2":
                n = float(input(Yellow + "Moles: " + Reset))
                M = float(input(Yellow + "Molar Mass: " + Reset))
                print("Ans :", n * M, "g")

            elif ch == "3":
                n = float(input(Yellow + "Moles: " + Reset))
                v = float(input(Yellow + "Volume (L): " + Reset))
                if v <= 0:
                    print(Red + "Invalid !" + Reset)
                else:
                    print("Ans :", n / v, "mol/L")

            elif ch == "4":
                m = float(input(Yellow + "Mass (g): " + Reset))
                v = float(input(Yellow + "Volume (mL): " + Reset))
                if v <= 0:
                    print(Red + "Invalid !" + Reset)
                else:
                    print("Ans :", m / v, "g/mL")

            elif ch == "5":
                n = float(input(Yellow + "Moles: " + Reset))
                print("Ans :", n * 6.022e23)

            else:
                print(Red + "Error" + Reset)

        except ValueError:
            print(Red + "Error: Invalid" + Reset)

def main():
    while True:
        print(" ")
        print(Green + "$"*50 + Reset)
        print(" ")
        print(Green + " SCIENCE CALCULATOR" + Reset)
        print(" ")
        print(Cyan + "1. Basic Math" + Reset)
        print(Cyan + "2. Scientific Math" + Reset)
        print(Cyan + "3. Physics Mode" + Reset)
        print(Cyan + "4. Chemistry Mode" + Reset)
        print(Red + "0. Exit" + Reset)
        print(Green + "$"*50 + Reset)

        ch = input(Yellow + "Choose Mode: " + Reset)

        if ch == "1":
            basic_math()
        elif ch == "2":
            scientific_math()
        elif ch == "3":
            physocs_mode()
        elif ch == "4":
            chemistry_mode()
        elif ch == "0":
            print(Green + "Good bye !" + Reset)
            break
        else:
            print(Red + "Error 404" + Reset)

main()
