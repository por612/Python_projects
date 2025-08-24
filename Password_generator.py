import random
import hashlib

#Taking Length From User
Length=input("Enter Length of Password->")
Length=int(Length)
def Word_generator(length):#PassWord Generator

    #Make three number for randow hash
    First_number=random.randint(1,1000000)
    Second_number=random.randint(1,1000000)
    thread_number=random.randint(1,1000000)

    #Making Random word
    Final_number=First_number*Second_number
    Final_number=Final_number/thread_number
    Word_pass="Password@Generator"+str(Final_number)

    #Making hash md5 with random numbers
    Hash_word=hashlib.md5()
    Hash_word.update(Word_pass.encode('utf-8'))
    Hash_pass=Hash_word.hexdigest()
    #Cut Password for Length of requested
    Real_pass=""
    number=0

    for Letter in Hash_pass:
       
        if length > number:
            Real_pass= Real_pass + Letter
            number= number+1
        else :
           break
    
    return Real_pass 


#Safer function



#Now Use Function for generte random password
Final_pass=Word_generator(Length)
print("Your Length -->"+str(Length))
print("Your Password -->"+Final_pass)