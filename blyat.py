buttons = [
    '7', '8', '9', '/',
    '4', '5', '6', '*',
    '1', '2', '3', '-',
    '0', '.', '=', '+'
]
for place, btn in enumerate(buttons):
    print(btn)
    for row in range(4):
        for column in range(4):
            print(f'row = {row}, column = {column}, btn =')
    break


