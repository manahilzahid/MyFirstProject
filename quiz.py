print("Welcome to my quiz game!")

playing = input("Do you want to play?")

if playing.lower() != "yes":
    quit()
    
print("Okay let's play 😊")
score = 0

answer = input("What is the capital city of France? ")
if answer.lower() == "paris":
    print("correct!")
    score += 1
else:
    print("Incorrect!")


answer = input("What is the largest planet in our solar system? ")
if answer.lower() == "jupiter":
    print("correct!")
    score += 1
else:
    print("Incorrect!")
    
    
answer = input("Who wrote the play Romeo and Juliet? ")
if answer.lower() == "william shakespeare":
    print("correct!")
    score += 1
else:
    print("Incorrect!")
    
    
answer = input("What is the hardest natural substance on Earth? ")
if answer.lower() == "diamond":
    print("correct!")
    score += 1
else:
    print("Incorrect!")
    
    
answer = input("Which continent is known as the Dark Continent? ")
if answer.lower() == "africa":
    print("correct!")
    score += 1
else:
    print("Incorrect!")
    
    
answer = input("Who painted the Mona Lisa? ")
if answer.lower() == "leonardo da vinci":
    print("correct!")
    score += 1
else:
    print("Incorrect!")
    

answer = input("What is the longest river in the world? ")
if answer.lower() == "nile":
    print("correct!")
    score += 1
else:
    print("Incorrect!")
    
    
answer = input("Who was the first person to set foot on the moon?  ")
if answer.lower() == "neil armstrong":
    print("correct!")
    score += 1
else:
    print("Incorrect!")
    
    
answer = input("What element has the atomic number 79? ")
if answer.lower() == "gold":
    print("correct!")
    score += 1
else:
    print("Incorrect!")
    
    
answer = input("What year did the titanic sink? ")
if answer.lower() == "1912":
    print("correct!")
    score += 1
else:
    print("Incorrect!")
    
print("you got" + str(score) + "questions correct")
percentage = (score/10 * 100)
print("you got" + str(percentage) + "%")

if percentage>80:
    print("Very good performance! 👍")
elif percentage>50:
    print("Average performance")
else:
    print("Poor performance")