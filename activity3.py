#take marks as input from user
print("Please enter the marks obtained in 4 subjects: ")
math=int(input("Math: "))
english=int(input("English: "))
science=int(input("Science: "))
hindi=int(input("Hindi: "))

# lets calculate the total percentage of marks 
sum = math + english + science + hindi
 
perc = (sum/400)*100
print(end = "percentage mark: ")
print(perc)