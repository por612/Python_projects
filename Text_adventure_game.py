

def Story(state):
    if state == 1:
        print("You are in a dark forest, do you:\n" \
        "1)go forward\n" \
        "2)go back\n")
        new_state=input()
        try:
            if int(new_state)==2:
                print("Game over!!\n")
                return 100
            else:
                return 2
        except ValueError:
            print("Invalid input!!, please select one of theis options\n")
            return Story(1)
    elif state == 2:
        print("Great. Now you can take key of door, do you:\n" \
        "1) take key\n" \
        "2) don't take and keep going through the forest.\n")
        new_state=input()
        try:
            if int(new_state)==1:
                print("Now you have a key.\n")
                return 2.1
            else :
                print("Good choice. Now you can run from the wolves\n")
                return 2.2
        except ValueError:
            print("Invalid input!!, please select one of theis options\n")
            return Story(2)
            
    elif state==2.1:
        print("Wolves are comming, do you:\n" \
        "1)run fast\n" \
        "2)shocked and stay\n")
        new_state=input()
        try :
            if int(new_state)==1:
                print("you can run so far choose a better choice.\n")
                return 2.11
            else :
                print("Wolves catch you.\n" \
                "Game over")
                return 100
        except ValueError:
            print("Invalid input!!, please select one of theis options\n")
            return Story(2.1)
    elif state== 2.11:
        print("you can run any more, do you:\n" \
        "1)clim from trees\n" \
        "2)tired and fall on ground\n")
        new_state=input()
        try :
            if int(new_state)==1:
                print("you climed up from a tree but wolves wating for you.\n")
                return 2.111
            else :
                print("Wolve catch you.\n" \
                "Game over!!\n")
                return 100
        except ValueError:
            print("Invalid input!!, please select one of theis options\n")
            return Story(2.11)
    elif state == 2.111:
        print("The weather is so cold, do you:\n" \
        "1) stay up there.\n" \
        "2) going down and run again.\n")
        new_state = input()
        try:
            if int(new_state)==1:
                print("you slept on tree and freezed.\n" \
                "Game over!!\n")
                return 100
            else:
                print("Wolves catch you.\n" \
                "Game over!!\n")
                return 100
        except ValueError:
            print("Invalid input!!, please select one of theis options\n")
            return Story(2.111)
    elif state==2.2:
        print("you take best choice now you run from wolves.\n")
        print(".......You Win.....")
        return 100

if __name__ =="__main__":
    state = 1
    while state != 100:
        state=Story(state)