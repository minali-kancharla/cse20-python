# Temperature converter

def celsius_to_fahrenheit(celsius):
    c = int(celsius)
    f = (9/5) * c + 32
    return f"converted temperature: {f:.1f}"

print(celsius_to_fahrenheit(0)) # 32.0
print(celsius_to_fahrenheit(25)) # 77.0
print(celsius_to_fahrenheit(100)) # 212.0

# Trace a function call

def mystery(x):
    y = x * 3
    return y + 2

result = mystery(4)
print(result)
print(mystery(2))

# output: 
# 14
# 8

