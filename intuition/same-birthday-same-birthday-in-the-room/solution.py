import functools as ft

def chance_shared(people, days):
    # people: how many people are in the room
    # days: how many equally likely birthdays there are (365 on Earth)
    # return the chance, from 0 to 1, that at least two of them share a birthday
    chances = 1 - ft.reduce(lambda result, current : result * (days - current)/days, [i for i in range(1, people)], 1)
   

    print(chances)
    print("--------")
    return chances
