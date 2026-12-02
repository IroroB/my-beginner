try:
    x = 1 / 0
except ZeroDivisionError as e:
    print(f'Error occurred: {e}')
