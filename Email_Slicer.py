Email=input("Enter your email -> ")
def Email_Slicer(Email):
    Passed=False
    Username=""
    Domain=""
    for Char in Email:
        if Char == "@":
            Passed=True
        elif Passed:
            Domain= Domain+Char
        elif not Passed:
            Username=Username+Char
    print("Username--> "+Username+"\nDomain--> "+Domain) 

Email_Slicer(Email)
