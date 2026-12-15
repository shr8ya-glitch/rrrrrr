input("A set with n elements has 2^n subsets. Press Enter.")
print("3 elements have 2^3 subsets=",2**3, "subsets")
print("Binary mask of 5:",bin(5)[2:],", selects position 0 and 2.")
n=int(input("Enter the number of elements:"))
print("n elements have 2^n subsets=",2**n, "subsets")


input("Bit probe shifts (n>>j) and checks if bit j is on. Press Enter.")
print("Bit probe of 5 is :", bin(5)[2:],(5>>2))
print("Bit probe of 7 is :", bin(7)[2:],(7>>2))
n=int(input("Enter the number of elements:"))
print("Bit probe of n is :", bin(n)[2:],(n>>2))

input("bit difference -XOR checks if both bits are different.Press Enter")
print("Binary of 5:",bin(5)[2:])
print("Binary of 3:",bin(3)[2:])
print("Bit difference of 5 and 3:",bin(5^3)[2:])