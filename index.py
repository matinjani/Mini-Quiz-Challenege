quiz={
    "what is the capital of france?" : "paris",
    "how many minutes are in a hour?" : "60",
    "what is the largest ocean on earth?" :"pacific" ,
    "Which planet is the closest to the sun?": "mercury" ,
    "Which element has the chemical symbol Na?": "sodium",
}
def quizz():
 score=0
 for idx,(question,correct_answer) in enumerate (quiz.items(),start=1):
   print(f"{idx}.{question}")
   answer=input("enter answer")
   if answer==correct_answer:
    print("correct!")
    score+=1
   else:
    print(f"Incorrect.The correct answer is {correct_answer}")
 print(f"Final score {score}/5")
 if score==5:
  print("Excellent!")
 elif score==4:
  print("Very good!")
 elif score==3:
  print("Average!")
 elif score==2:
  print("Poor!")
 else:
  print("too poor! Work hard")
quizz()