print("Welcome to my computer quiz")
playing = input("do you really want to play?  ")
if playing.lower() != "yes":
    quit()

print("Okay lets play!")
score =0

answer = input("what does cpu stand for?")
if answer.lower() == "central processing unit":
    print("you are correct!")
    score += 1

else:
    print("incorrect!")

answer = input("what does gpu stand for?")
if answer.lower() == "graphics processing unit":
    print("you are correct!")
    score += 1

else:
    print("incorrect!")

answer = input("what does ram stand for?")
if answer.lower() == "random access memory":
    print("you are correct!")
    score += 1
else:
    print("incorrect!")

answer = input("what does rom stand for?")
if answer.lower() == "read only memory":
    print("you are correct!")
    score += 1
else:
    print("incorrect!")

answer = input("what does ps stand for?")
if answer.lower() == "power supply":
    print("you are correct!")
    score += 1
else:
    print("incorrect!")

print("You got " + str(score) + " "+ "questions correct!") 
print("you got " + str((score/5) * 100) + " " + "percent!")