#Taking total amount as input from user
amount = int(input("please enter the amount for withdrawal: "))

#calculating the number of notes of diffrent denominations
note_1 = amount//100
note_2 = (amount%100)//50
note_3 = ((amount%100)%50)//10


print("The number of 100 rupee: " , note_1)
print("The number of 50 rupee: " , note_2)
print("The number of 10 rupee: " , note_3)