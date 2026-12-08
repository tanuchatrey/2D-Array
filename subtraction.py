# Function to subtract two 2D arrays
def subtract_array(A, B):
    result = []

    for i in range(len(A)):
        row = []
        for j in range(len(A[0])):
            row.append(A[i][j] - B[i][j])
        result.append(row)

    return result


# First 2D Array
A = [
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
]

# Second 2D Array
B = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# Function call
result = subtract_array(A, B)

# Display result
print("Subtraction of Two 2D Arrays:")

for row in result:
    print(row)
