# Function to add two 2D arrays
def add_matrix(A, B):
    result = []

    for i in range(len(A)):
        row = []
        for j in range(len(A[0])):
            row.append(A[i][j] + B[i][j])
        result.append(row)

    return result


# Input rows and columns
rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))

# Input first matrix
print("Enter elements of first matrix:")
A = []

for i in range(rows):
    row = []
    for j in range(cols):
        value = int(input(f"Enter element [{i}][{j}]: "))
        row.append(value)
    A.append(row)

# Input second matrix
print("Enter elements of second matrix:")
B = []

for i in range(rows):
    row = []
    for j in range(cols):
        value = int(input(f"Enter element [{i}][{j}]: "))
        row.append(value)
    B.append(row)

# Add matrices
result = add_matrix(A, B)

# Display result
print("\nAddition of two matrices:")

for row in result:
    print(row)
