#Beatrice Puyang Ak Pius (C02)
#Problem Description: Define a function called login that accepts the correct PIN

def login (correct_PIN):
    for i in range (3):
        PIN = (input("Enter PIN:"))
        if PIN == correct_PIN:
            print ("Access Granted")
            return
        else:
             print ("Wrong PIN")
    print ("Account locked")
correct_PIN = login("1234") #main part