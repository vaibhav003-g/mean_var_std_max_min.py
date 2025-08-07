import numpy as np

# Ask the user how many elements they want in the array
n = int(input("Enter number of elements in the array: "))

# Create an empty list to store user inputs
elements = []

# Loop to take n inputs
for i in range(n):
    val = float(input(f"Enter element {i+1}: "))
    elements.append(val)

if n != 9:
    print("Please enter exactly 9 elements.")
else:
    a = np.array(elements).reshape(3, 3)

    def calculate(arr):
        comp = {
            "Mean": [np.mean(arr, axis=0).tolist(), np.mean(arr, axis=1).tolist(), np.mean(arr.flatten())],
            "Variance": [np.var(arr, axis=0).tolist(), np.var(arr, axis=1).tolist(), np.var(arr.flatten())],
            "Standard Deviation": [np.std(arr, axis=0).tolist(), np.std(arr, axis=1).tolist(), np.std(arr.flatten())],
            "Max": [np.max(arr, axis=0).tolist(), np.max(arr, axis=1).tolist(), np.max(arr.flatten())],
            "Min": [np.min(arr, axis=0).tolist(), np.min(arr, axis=1).tolist(), np.min(arr.flatten())],
            "Sum": [np.sum(arr, axis=0).tolist(), np.sum(arr, axis=1).tolist(), np.sum(arr.flatten())]
        }
        return comp

    result = calculate(a)
    for key, value in result.items():
        print(f"{key}: {value}")