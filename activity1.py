print("Enter marks obtained in 8 subjects")
geography=int(input("geograhy:"))
history=int(input("history:"))
islamiat=int(input("islamiat:"))
english=int(input("english:"))
chemistry=int(input("chemistry:"))
physics=int(input("physics:"))
arts=int(input("arts:"))
urdu=int(input("urdu:"))
sum = geography+history+islamiat+english+chemistry+physics+arts+urdu
print("sum of geography,history,islamiat,english,chemistry,physics,arts,urdu")
perc =(sum/800)*100
print(end="Percentage mark =")
print(perc)