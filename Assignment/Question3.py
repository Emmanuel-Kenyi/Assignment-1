# Question 3
numbers = []

# User enters five numbers
for i in range(5):
    num = int(input(f"Enter number {i+1}: "))
    numbers.append(num)

def analyze_list(L):
    total = sum(L)
    maximum = max(L)
    minimum = min(L)
    return (total, maximum, minimum)

results = analyze_list(numbers)
print(f"Sum: {results[0]}, Max: {results[1]}, Min: {results[2]}")
