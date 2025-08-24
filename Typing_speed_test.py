import time
from inputimeout import inputimeout,TimeoutOccurred 

Test_Text="The quick brown fox jumps over the lazy dog. Every moment is a fresh beginning. Practice makes progress, not perfection.\n" \
" Stay focused, type with rhythm, and let your fingers flow naturally across the keys."
print(Test_Text)

def Start():
    for Secen in (1,3):
        print(f" -- Test start from {Secen} secens....")
        time.sleep(1) 

def Test():
    Start_time=time.time()
    Client_text=input("Start typing..\n")
    End_time=time.time()
    Total_time=(End_time-Start_time)/60

    return Client_text,Total_time
        

def Calculate_Speed(Test_Text):
    Client_text,Total_time=Test()
    Correct_chars=sum(1 for index,char in enumerate(Client_text) if index<len(Test_Text) and char== Test_Text[index] )
    wpm=(len(Client_text)/5)/Total_time
    accuracy=(Correct_chars/len(Test_Text))*100
    print(f"Total time       --> {round(Total_time*60,2)} seconds")
    print(f"Your speed is    --> {round(wpm,2)} WPM" )
    print(f"Your accuracy is --> {round(accuracy,2)} %")
    
Start()
Calculate_Speed(Test_Text)
    