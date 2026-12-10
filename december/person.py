# 5 questions
# 3 choices (a,b,c)
# questions in dictionary and also answers
# function to run the quiz


questions = {
    "A":"Favorite music genre?",
    "B":"Favorite hobby?",
    "C":"Favorite show?",
    "D":"Favorite color?",
    "E":"Favorite time of day?"
}
    
# for a in questions.items():
#     print(a, end="\n")


# jax, pomni, ragatha, zooble, kinger, gangle, caine


answers = {
    "A":
    {
    "a":"Rock/Metal",
    "b":"Fan Songs",
    "c":"R&B/Jazz"
    },
    "B":
    {
    "a":"Sewing and/or Crochet",
    "b":"Painting and/or Drawing",
    "c":"Writing and/or Reading"
},
    "C":
    {
    "a":"Fairy Tale",
    "b":"The Amazing Digital Circus",
    "c":"Other"
},
    "D":
    {
    "a":"Red",
    "b":"Yellow",
    "c":"Blue"
},
    "E":
    {
    "a":"Morning",
    "b":"Afternoon",
    "c":"Night"
}
}



"""
a = {
    "a":"Rock/Metal",
    "b":"Fan songs",
    "c":"R&B/Jazz"
}

b = {
    "a":"Sewing and/or Crochet",
    "b":"Painting and/or Drawing",
    "c":"Writing and/or Reading"
}

c = {
    "a":"Fairy Tale",
    "b":"The Amazing Digital Circus",
    "c":"Other"
}
d = {
    "a":"Red",
    "b":"Yellow",
    "c":"Blue"
}
e = {
    "a":"Morning",
    "b":"Afternoon",
    "c":"Night"
}
"""


def quiz():    
    total = 0

    ctr = 0
    
    for x in answers.values():
        print(x,end="\n")
        answer = input("\nAnswer (a,b,c): ").lower()
        ctr += 1

    if "a" in answer:
        total += 15
    elif "b" in answer:
        total += 10
    elif "c" in answer:
        total += 5
    else:
        print("Try again!")

    print("\nYour total is: " + str(total))

quiz()
# this is so broken






    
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