# Function to multiply two 2D arrays
def multiply_array(A, B):
    result = []

    for i in range(len(A)):
        row = []
        for j in range(len(B[0])):
            sum = 0
            for k in range(len(B)):
                sum = sum + A[i][k] * B[k][j]

            row.append(sum)

        result.append(row)

    return result


# First 2D Array
A = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# Second 2D Array
B = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# Function call
result = multiply_array(A, B)

# Display result
print("Multiplication of Two 2D Arrays:")

for row in result:
    print(row)
  
