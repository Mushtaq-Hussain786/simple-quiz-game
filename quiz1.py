print("welcome to my quiz game")
playing=input("Do you want to play game?")
if playing.lower() !='yes':
    quit()
print("Let's start to play")
score=0
answer=input("what does HTML stands for")
if answer.lower() == 'hypet text markup language':
    score +=1
    print("correct")
else:
    print("not correct")

answer=input("what does CSS stands for")
if answer.lower() =='cascade style sheet':
    score +=1
    print("correct")
else:
    print("not correct")

answer=input("what does GPU stands for")
if answer.lower() =='graphic processing unit':
    score +=1
    print("correct")
else:
    print("not correct")

answer=input("what does CPU stands for")
if answer.lower() =='centrel processing unit':
    score +=1
    print("correct")
else:
    print("not correct")

print(f'you seclect {score} correct quiz')
print(f'you got {str((score/4)*100)} % score')