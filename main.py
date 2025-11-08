withdraw=int(input("How much money do you want to withdraw?"))
note_100=withdraw//100
note_50=(withdraw%100)//50
note_10=((withdraw%100)%50)//10
print(note_100)
print(note_50)
print(note_10)