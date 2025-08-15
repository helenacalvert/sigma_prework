number_list = [100, -100]


def max_and_min(list):
    max = list[0]
    min = list[0]
    for number in list:
        if number > max:
            max = number
        if number < min:
            min = number
    return [min, max]


print(max_and_min(number_list))
