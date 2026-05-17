out = 0
tag = 0
kite = 0
flag = 0

def statusR1():
    global out
    if out == 0:
        return "Fail"
    if out == 1:
        return "Success"

def statusR2():
    global tag
    if tag == 0:
        return "Fail"
    if tag == 1:
        return "Success"

import pymysql

def connecting():

    global kite
    global flag
    global num
    global length
    global word

    mydb = pymysql.connect(
        host="localhost",
        user="root"
    )

    mycursor = mydb.cursor()

    mycursor.execute("CREATE DATABASE IF NOT EXISTS WORDLE")

    mycursor.execute("USE WORDLE")
    mycursor.execute("""
    CREATE TABLE IF NOT EXISTS ATTEMPT_HISTORY(
        WORD_LENGTH INT,
        STATUS_R1 VARCHAR(7),
        TRIALS_R1 INT,
        WORD_ASSIGNED VARCHAR(20),
        STATUS_R2 VARCHAR(7),
        TRIALS_R2 INT
    )
    """)
    query = """
    INSERT INTO ATTEMPT_HISTORY
    VALUES (%s, %s, %s, %s, %s, %s)
    """

    values = (length, statusR1(), kite, word, statusR2(), flag)

    mycursor.execute(query, values)
    mydb.commit()

#For code layout
from sys import exit

from time import sleep

def print_slow(txt):
    print('\n')
    for x in txt:
        print(x, end='', flush=True)
        sleep(0.05)
def print_slow2(txt):
    for x in txt:
        print(x, end='', flush=True)
        sleep(0.05)
def print_slow3(txt):
    for x in txt:
        print(x, end=', ', flush=True)
        sleep(0.05)
def print_slow4(txt):
    for x in txt:
        print(x, end=' ', flush=True)
        sleep(0.05)
def print_slow5(txt):
    for x in txt:
        print(x, end=' ', flush=True)
        sleep(0.05)


#ROUND2
def ROUND2():
    global num
    global length
    global word
    global out
    if length<6:
        t=length
    else:
        t=length+1


    print_slow("Let's guess!")
    print("\n")
    LIST=['"']
    for m in range(length):
        LIST.append("_")
    LIST.append('"')
    print_slow4(LIST)
    print("\n")
    i=1

    while i<=t:
        if i!=1:
            print("\n")
        print_slow("TRIAL ")
        print_slow2(str(i))
        if i==t:
            print_slow("(Last chance! You can do this!)")
        print_slow("Enter your guess: ")
        guess=input()

        if guess==word and i==1:
            print_slow("Woah! Absolutely correct, congrats! You win :)")
            out=1
            print_slow("Enter 's' to play again or 'n' to exit: ")
            if input()=="s":
                num=start_game()
                word=wordgenerator()
                length=len(word)
                ROUND1()
            else:
                break

        elif guess==word and i==t:
            print_slow("Phew! You got it, congrats!")
            out=1
            print("\n")
            print_slow("Enter 's' to play again or 'n' to exit: ")
            
            if input()=="s":
                num=start_game()
                word=wordgenerator()
                length=len(word)
                ROUND1()
            else:
                break
        
        elif guess==word:
            print_slow("Yay! Congrats! You win :)")
            out=1
            print("\n")
            print_slow("Enter 's' to play again or 'n' to exit: ")
            if input()=="s":
                num=start_game()
                word=wordgenerator()
                length=len(word)
                ROUND1()
            else:
                break
        
        elif i==t and guess!=word:
            print_slow("Hard luck, you couldn't guess the word!")
            out=0
            print_slow( "It was: ")
            print_slow2(word)
            print_slow2(" ;)")
            print("\n")
            print_slow("Enter 's' to play again or 'n' to exit: ")
            if input()=="s":
                num=start_game()
                word=wordgenerator()
                length=len(word)
                ROUND1()
            else:
                break

        elif len(guess)==length and guess!=word:
            flag=0
            letter_count1=[]
            letter_count2=[]
            List1=[]
            List2=[]
            List3=[]
            List=['"']
            c=0
            for j in range(length):
                if guess.count(guess[j])==1:
                    if guess[j] in word and guess[j]!=word[j]:
                        List.append("_")
                        letter_count1.append(guess[j])
                        flag=1
                    elif guess[j] in word and guess[j]==word[j]:
                        List.append(guess[j])
                        letter_count2.append(guess[j])
                        flag=1
                    elif j==length-1 and flag==0:
                        print_slow("Nope, try a different word, none of these letters is right... ")
                    elif guess[j] not in word:
                        List.append("_")

                elif guess.count(guess[j])>1:

                    if guess.count(guess[j])<=word.count(guess[j]):
                        if guess[j] in word and guess[j]!=word[j]:
                            if List1.count(guess[j]) <= word.count(guess[j]):
                                List1.extend([guess[j],"[","on", "position", j+1,"],"])
                                List.append("_")
                                flag=1
                                continue
                        elif guess[j] in word and guess[j]==word[j]:
                            if List2.count(guess[j]) <= word.count(guess[j]):
                                List2.extend([guess[j],"[","on", "position", j+1, "],"])
                                List.append(guess[j])
                                flag=1
                                continue
                        elif j==length-1 and flag==0:
                            print_slow("Nope, try a different word, none of these letters is right... ")
                        elif guess[j] not in word:
                            List.append("_")

                    elif guess.count(guess[j])>word.count(guess[j]):
                        if guess[j] in word and guess[j]==word[j]:
                            List2.extend([guess[j],"[","on", "position", j+1, "],"])
                            List.append(guess[j])
                            flag=1
                        elif guess[j] in word and guess[j]!=word[j] and guess[j] not in List3:
                            c+=1
                            List3.extend([word.count(guess[j]), guess[j], ","])
                            List.append("_")
                            flag=1
                        elif guess[j] in word and guess[j]!=word[j] and guess[j] in List3:
                            List.append("_")
                        elif j==length-1 and flag==0:
                            print_slow("Nope, try a different word, none of these letters is right... ")
                        elif guess[j] not in word:
                            List.append("_")

            if flag==1:
                if (len(letter_count1)+len(List1))>=length//2 or (len(letter_count2)+len(List2))>=length//2:
                    print_slow("Almost!")
                if c!=0:
                    print("\n")
                    print_slow2("(In all, ")
                    print_slow4(List3)
                    print_slow2("present in the word, but your guess has more.)")
                if len(letter_count1)!=0 or len(List1)!=0:
                    print("\n")
                    print_slow3(letter_count1)
                    print_slow4(List1)
                    print_slow2("present in the word, but not in the correct position.")
                if len(letter_count2)!=0 or len(List2)!=0:
                    print("\n")
                    print_slow3(letter_count2)
                    print_slow4(List2)
                    print_slow2("present in the word, and in the correct position.")
                
            List.append('"')
            print("\n")
            print_slow5(List)
            print("\n")

            print_slow("Come on!")
            if i<t-1 and i>0:
                print_slow2(" You have ")
                print_slow2(str(t-i))
                print_slow2(" trials left.")
            print_slow2(" Give it a try again... ")

            i+=1

        elif len(guess)!=len(word):
            print("")
            print_slow2("Oops, that's not a valid guess! It should have ")
            print_slow2(str(length))
            print_slow2(" letters but you entered ")
            print_slow2(str(len(guess)))
        
        else:
            print_slow("invalid entry")



#ROUND 2 Display
def ROUND2_Display():
    print_slow("You're halfway there :)")
    global length
    if length<6:
        t=length
    else:
        t=length+1
    
    print("\n")
    print_slow2("Now, you need to guess this ")
    print_slow2(str(length))
    print_slow2(" letter word in ")
    print_slow2(str(t))
    print_slow2(" tries")
    print("\n")
    
    print_slow("Are you ready? (y for 'yes' or n for 'no'): ")
    take=input()
    if take=="n":
        exit()
    elif take=="y":
        ROUND2()

#ROUND 1
def ROUND1():
    global num
    global tag
    if num-4==1:
        print_slow("A word has been selected for you. Let's begin with ROUND 1.")
        print_slow("You have to guess the possible number of letters (3 to ")
        print_slow2(str(num))
        print_slow2(") in ")
        print_slow2(str(num-4))
        print_slow2(" attempt. Here you go!")
    else:
        print_slow("A word has been selected for you. Let's begin with ROUND 1.")
        print_slow("You have to guess the possible number of letters (3 to ")
        print_slow2(str(num))
        print_slow2(") in ")
        print_slow2(str(num-4))
        print_slow2(" attempts. Here you go! ")

    global word
    global length
    #print("[",length,"]")
    kite = 1
    while kite<=num-4:
        print_slow("TRIAL ")
        print_slow2(str(kite))
        print_slow2(":")
        if kite==num-4 and num-4!=1:
            print_slow("(Last chance! You got this!)")
        print_slow("Enter your guess: ")
        user = int(input())

        if user==length and kite==num-4:
            print_slow("Phew, you have guessed it right! Heading to ROUND 2...")
            ROUND2_Display()
            tag=1

        elif user==length:
            print_slow("That's correct! Heading to ROUND 2...")
            ROUND2_Display()
            tag=1

        elif user!=length and kite==num-4:
            print_slow("Your trials are over! The nummber was: ")
            print_slow2(str(length))
            tag=0
            print_slow("Please enter 'n' to exit or 's' to play again if you wish! ")
            if input()=="s":
                num=start_game()
                word=wordgenerator()
                length=len(word)
                ROUND1()
            else:
                break
        else:
            print_slow("Sorry, that's a wrong guess! Try again... ")
        
        kite += 1

#Word Generator function
def wordgenerator():
    import random

    print_slow("Hang on, digging out a tricky word for you to guess...")

    global num

    file = open("Dictionary_for_Project.txt", "r")

    words = []

    for line in file:
        for word in line.split():

            word = word.strip().lower()

            if word.isalpha() and 3 <= len(word) <= num:
                words.append(word)

    file.close()

    if len(words) == 0:
        print("\nNo valid words found!")
        exit()

    chosen_word = random.choice(words)

    print("\n")
    print_slow("Alrighty!")
    print(word)

    return chosen_word

#Start of the Game
def start_game():
    print_slow("Enter the maximum number of letters (5 to 20) you want in the word: ")
    return int(input())


#Start of the Program
#Rules for the program
def rules():
    print_slow("Rules for the game are: ")
    print_slow("1. There are two rounds (ROUND 1 AND ROUND 2) that you need to clear in order to win this game.")
    print_slow("2. In ROUND 1, you have to guess the number of letters that the generated word has (3 to the maximum limit chosen by you) in limited number of chances.")
    print_slow("3. If you guess the number correctly, you proceed to ROUND 2.")
    print_slow("4. In ROUND 2, you need to guess this word in limited number of trials.")
    print_slow("5. After every guess that you enter, you'll get feedback based on:")
    print_slow(" i) letters that occur in the word, but are at the wrong position in your guess,")
    print_slow(" ii) letters that occur in the desired word and are at the right position in your guess as well.")
    print_slow("THAT'S IT FOR THE RULES! LET'S BEGIN WITH THE GAME... GOOD LUCK!!")

print_slow("Are you done solving your Wordle for today and looking for a new word?")
print_slow("Well, you are at the right place! Welcome to our version of Wordle!!")
print_slow("Press 'r' to first know the rules for the game or press 's' to start the game: ")

start=input()
if start=='r':
    rules()
num=start_game()
word=wordgenerator()
length=len(word)
#print(length, word)
ROUND1()
connecting()