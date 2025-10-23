import numpy as np
# Function to add two matrices
def add_matrices(A, B):
    return np.add(A, B)

# Function to subtract two matrices
def subtract_matrices(A, B):
    return np.subtract(A, B)

# Function to multiply two matrices
def multiply_matrices(A, B):
    return np.dot(A, B)

# Function to transpose a matrix
def transpose_matrix(A):
    return np.transpose(A)

# Function to calculate determinant
def determinant_matrix(A):
    return np.linalg.det(A)
def input_matrix(name):
    print(f"\nEnter the dimensions of Matrix {name}:")
    rows = int(input("Number of rows: "))
    cols = int(input("Number of columns: "))
    
    print(f"Enter the elements of Matrix {name} row by row, separated by spaces:")
    matrix = []
    for i in range(rows):
        row = list(map(float, input(f"Row {i+1}: ").split()))
        if len(row) != cols:
            print("Error: Number of elements in the row does not match the number of columns.")
            return None
        matrix.append(row)
    
    return np.array(matrix)
def matrix_tool():
    print("=== Welcome to Matrix Operations Tool ===")
    
    while True:
        print("\nSelect an operation:")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Transpose")
        print("5. Determinant")
        print("6. Exit")
        
        choice = input("Enter your choice (1-6): ")
        
        if choice == '1':
            A = input_matrix("A")
            B = input_matrix("B")
            if A is not None and B is not None:
                if A.shape != B.shape:
                    print("Error: Matrices must have the same dimensions for addition.")
                else:
                    result = add_matrices(A, B)
                    print("\nResult of A + B:")
                    print(result)
                    
        elif choice == '2':
            A = input_matrix("A")
            B = input_matrix("B")
            if A is not None and B is not None:
                if A.shape != B.shape:
                    print("Error: Matrices must have the same dimensions for subtraction.")
                else:
                    result = subtract_matrices(A, B)
                    print("\nResult of A - B:")
                    print(result)
                    
        elif choice == '3':
            A = input_matrix("A")
            B = input_matrix("B")
            if A is not None and B is not None:
                if A.shape[1] != B.shape[0]:
                    print("Error: Number of columns in A must equal number of rows in B for multiplication.")
                else:
                    result = multiply_matrices(A, B)
                    print("\nResult of A x B:")
                    print(result)
                    
        elif choice == '4':
            A = input_matrix("A")
            if A is not None:
                result = transpose_matrix(A)
                print("\nTranspose of A:")
                print(result)
                
        elif choice == '5':
            A = input_matrix("A")
            if A is not None:
                if A.shape[0] != A.shape[1]:
                    print("Error: Determinant can only be calculated for square matrices.")
                else:
                    result = determinant_matrix(A)
                    print(f"\nDeterminant of A: {result}")
                    
        elif choice == '6':
            print("Exiting Matrix Operations Tool. Goodbye!")
            break
        else:
            print("Invalid choice! Please select a number between 1 and 6.")

            
if __name__ == "__main__":
    matrix_tool()
