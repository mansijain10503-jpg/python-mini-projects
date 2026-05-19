print("-----STUDENT RESULT-----")

name=input("Name:")
maths=int(input("Maths:"))
science=int(input("Science:"))
english=int(input("English:"))

total=maths+science+english
print("Total Marks Obtained:",total)


perc=(total/300)*100
print("Percentage:",perc,"%")


if maths<33 or science<33 or english<33:
    print("Result: Fail")
else:
    print("Result: Pass")


highest=max(maths,science,english)
print("Highest Marks",highest)


if perc>=90:
    print("Grade: A")
    print("Remarks: Excellent performance! Keep it up ")
elif perc>=75:
    print("Grade: B")
    print("Remarks: good Performance need Improvement and give better in future")
elif perc>=65:
    print("Grade: C")
    print("Remarks: very Improvement needed")
elif perc>=40:
    print("Grade: D")
    print("Remarks: Only Pass need to study more and more")
else:
    print("Grade: E*")
    print("Fail")
    print("Fail Very bad Result. REPEAT THE CLASS")


