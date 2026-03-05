set1 = {int(input("Enter no.1 of set 1: ")), int(input("Enter no.2 of set 1: ")), int(input("Enter no.3 of set 1: "))}
set2 = {int(input("\nEnter no.1 of set 2: ")), int(input("Enter no.2 of set 2: "))}

result = set1.symmetric_difference(set2)

print("\n\nSymmetric Difference:", result)