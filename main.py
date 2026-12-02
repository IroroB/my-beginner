def divide(a, b):
    result = a / b
    return result
try:
     b = 0
except ZeroDivisionError as e:
    print(f'b must be a nonzero number {e}')

print(divide(10, 2))
print(divide(15, 0))


def divide(a, b):
    try:
        result = a / b
        return result
    except ZeroDivisionError as e:
        print(f"b must be a nonzero number: {e}")
        return None


print(divide(10, 2))
print(divide(15, 0))
