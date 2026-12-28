score = 0#global 
def add_points(points):#parameter
    global score
    bonus = 5 #loal
    score += points + bonus

add_points(10)
add_points(20)
print(score)