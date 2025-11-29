import matplotlib.pyplot as plt
import numpy as np

print("1) Direct Proportionality Graph")
print("2) Inverse Proportionality Graph\n")

question = input("Enter (1 or 2)\n>>>> ")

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

else:
    print("Invalid input. Enter 1 or 2.")
