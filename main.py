Word=input("Enter word here:").lower()
Letter=input("Enter the letter you want to check:").lower()
i=0
count=0

while(i<len(Word)):
    if(Word[i]==Letter):
        count+=1
    i+=1
print(f"The number of times the letter {Letter} is in the word {Word} is {count}")