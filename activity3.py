math = int(input("Math score: "))
english = int(input("English score: "))
science = int(input("Science score: "))
spanish = int(input("Spanish score: "))

sum = math + english + science + spanish
print("The sum of the score for the 4 subjects are: ", sum)

perc = (sum/400)*100

print(end= "Percentage mark: ")
print(perc)