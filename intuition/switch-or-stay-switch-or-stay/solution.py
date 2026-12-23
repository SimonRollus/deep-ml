def chance_if_switch(doors, opened, host_knows):
    # doors: how many doors there are; the prize is behind one at random, and you picked door 1
    # opened: how many of the other doors the host opened, all of them empty
    # host_knows: True if the host knows where the prize is (he only opens empty doors), False if he opened doors at random and they happened to be empty
    # return the chance you win if you switch to one particular other door that's still closed
    print(doors)
    print(opened)
    print(host_knows)
    chance = (doors-1)/doors*1/(doors-opened-1) if host_knows else 1/(doors-opened)
    print(chance)
    print("--------")
    return chance
