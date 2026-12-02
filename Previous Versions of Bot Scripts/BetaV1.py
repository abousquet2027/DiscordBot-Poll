###########**** Beta 0.1 **###########

#Storage were polls are saved temp

polls = ["None"]

answers = [] #not in use TBD

print("")
print("Welcome to the Poll!")
poll = input("What is the Poll Topic: ")

#Will Ask the users for how many options with conditions
limit = int(input("How many options do you want to ask: "))

if limit < 1:
    print("You must ask at least one question.")
    limit = int(input("How many options do you want to ask: "))
elif limit > 10:
    print("You can only ask a maximum of 10 options.")
    limit = int(input("How many options do you want to ask: "))


#Will ask the user for all the options and display the variable number option
for i in range(limit):
    opt = input(f"What is option {i + 1}: ")
    polls.append(opt)

print("")
print("The options are: ")
for j in range(len(polls)):
    print(j, "-", polls[j])
    votes = int(input("Please vote: "))

if votes == len(polls):
    print(f"You selected: {polls[votes]}") #pulls the variable from the list

else:
    print("Enter a valid option")
    # will need to do a try catch to validate exceptions #
    # Otherwise program will crash #