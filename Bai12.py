numbers_x = [10, 20, 30, 40, 10]
numbers_y = [75, 65, 35, 75, 30]
def check(numbers_list):
    x = numbers_list[0]
    y = numbers_list[-1]
    if x == y:
        return True
    else:
        return False

print(f'Given list: {numbers_x} result is {check(numbers_x)}')
print(f'Given list: {numbers_y} result is {check(numbers_y)}')
