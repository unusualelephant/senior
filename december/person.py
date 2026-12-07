# 5 questions
# 3 choices (a,b,c)
# questions in dictionary and also answers
# function to run the quiz


questions = {
    "A":"Favorite food?(out of the options):",
    "B":"Favorite color?",
    "C":"Favorite season?",
    "D":"Star sign?",
    "E":"Favorite time of day?"
}
    
# for a in questions.items():
#     print(a, end="\n")


# jax, pomni, ragatha, zooble, kinger, gangle, caine

answers = {
    "x":"a",
    "y":"b",
    "z":"c"
}

x = {
    "a":"",
    "b":"",
    "c":""
}
y = {
    "a":"",
    "b":"",
    "c":""
}
z = {
    "a":"",
    "b":"",
    "c":""
}


total = 0

answer = "".lower()

while True:
    answer = input(questions["A"] + " (a,b,c): ")
    # until i think of another way to do this this is how im doing it..... sadly

    answer = input(questions["B"])
    if "a" in answer:
        total += 15
    elif "b" in answer:
        total += 10
    elif "c" in answer:
        total += 5
    else:
        print("Oops..!")
        break
print("You quit!")
print(total)





    
"""
total = 0
for :
    q1 = input(question)
    if q1 == "a":
        total += 1
    if q1 == "b":
        total += 2
    else:
        total += 3

print(total)


while True:

    quiz()

    

    

    answers = [
    # q1: "What type of games do you like to play?"
    ans1={"a":"rpg", "b":"open world","c":"visual novel"}

    ans2={"a":"afiuewhai","b":"open world","c":"visual novel"}

    ans3={"a":"afiuewhai","b":"open world","c":"visual novel"}

    ans4={"a":"afiuewhai","b":"open world","c":"visual novel"}

    ans5={"a":"afiuewhai","b":"open world","c":"visual novel"}
    ]



  
    
    #Quesiton 1: What type of games do you like to play?W
    # visual novel, rpg, action, horror, puzzle, simulation, strategy, and indie
    #Question 2:
    #Question 3:
    #Question 4:
    #Question 5:
    #Your restult:introvert, extrovert, ambivert

"""