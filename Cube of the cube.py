def cube(number):
    return number*number*number

def divthree(number):
    if number%3==0:
        return cube(number)
    else:
        return(False);
print(divthree(9))
print(divthree(7827))
        