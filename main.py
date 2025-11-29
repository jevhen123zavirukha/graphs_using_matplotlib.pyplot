import matplotlib.pyplot as plt
import numpy as np


list_of_commands = ["Direct Proportionality Graph", "Inverse Proportionality Graph",
                    "Linear Function", "Quadratic Function", "Square root Function",

                    ]

i = 1
for command in list_of_commands:
    print(f"{i}) {command}")
    i += 1

i -= 1
print()

question = input("Enter (1 or 2 or...)\n>>>> ")

# ---------------------------
# 1) Direct Proportionality Graph
# ---------------------------
if question == "1":
    k = 2 * 3

    x = np.linspace(0, 10, 100)
    y = k * x

    plt.plot(x, y)
    plt.xlabel("x")
    plt.ylabel(f"y = {k}x")
    plt.title(f"Direct Proportionality Graph (k = {k})")
    plt.grid(True)

    plt.show()

# ---------------------------
# 2) Inverse Proportionality Graph
# ---------------------------
elif question == "2":
    k = 2 / 3
    k = round(k, 2)
    x = np.linspace(1, 10, 100)  # x != 0, or will be error by division zero
    y = k / x

    plt.plot(x, y)
    plt.xlabel("x")
    plt.ylabel(f"y = {k} /x")
    plt.title(f"Inverse Proportionality Graph (k = {k})")
    plt.grid(True)

    plt.show()

# ---------------------------
# 3) Linear Function
# ---------------------------
elif question == "3":
    a = float(input("Enter a: "))
    b = float(input("Enter b: "))
    x = np.linspace(-10, 10, 200)
    y = a * x + b

    plt.plot(x, y)
    plt.title(f"Linear Function: y = {a}x + {b}")
    plt.xlabel("x")
    plt.ylabel(f"y = {a}x + {b}")
    plt.grid(True)
    plt.show()

# ---------------------------
# 4) Quadratic Function
# ---------------------------
elif question == "4":
    a = float(input("Enter a: "))
    b = float(input("Enter b: "))
    c = float(input("Enter c: "))
    x = np.linspace(-10, 10, 400)
    y = a*x**2 + b*x + c

    plt.plot(x, y)
    plt.title(f"Quadratic Function: y = {a}x² + {b}x + {c}")
    plt.xlabel("x")
    plt.ylabel(f"y = {a}x² + {b}x + {c}")
    plt.grid(True)
    plt.show()

# ---------------------------
# 5) Square root Function
# ---------------------------
elif question == "5":
    x = np.linspace(0, 25, 200)
    y = np.sqrt(x)

    plt.plot(x, y)
    plt.title("Square Root Function: y = √x")
    plt.xlabel("x")
    plt.ylabel("y = √x")
    plt.grid(True)
    plt.show()

else:
    print(f"Invalid input. Enter number 1–{i}.")
