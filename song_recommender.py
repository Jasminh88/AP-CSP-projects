#USA Top 50 Song Recommender
#recommend a song to the user based on their request

#Init
import pandas as pd
import random
import re
import string
data = pd.read_csv('usatop50.csv')


#Arrays
id = data['id'].tolist()
position = data['Position'].tolist()
track_name = data['Track Name'].tolist()
artist = data['Artist'].tolist()
popularity = data['Popularity'].tolist()

filter = []


#Functions
#Collabrative

def top_songs(number):
#This function filters and displays a random song based on user-specified minimum chart position (e.g., Top 25, Top 10)
    for i in range(len(position)):
        if position[i] <= number:
            filter.append(data.loc[i])
    random_rec = random.choice(filter)
    print(random_rec)
    filter.clear()

def artist_pick(name):
    for i in range(len(artist)):
        if name.capitalize() in artist[i] :
              filter.append(data.loc[i])
    try:
        random_rec = random.choice(filter)
        print(random_rec)
        filter.clear()
    except:
        print("No matching artists are found in the Top 50 USA. Please try again and select another artist.")

def popular(score):
    #This function filters and displays a random song based on user-specified minimum song popularity score
    for i in range(len(popularity)):
        if popularity[i] >= score:
            filter.append(data.loc[i])
    random_rec = random.choice(filter)
    print(random_rec)
    filter.clear()

def search_track(title):
    #This function allows user to search for a song with their word input
    for i in range(len(track_name)):
        #filters the track_name array when it contains any form of the user-specified word
        if title.lower() in track_name[i] or title.capitalize() in track_name[i] or title.upper() in track_name[i]:
            filter.append(data.loc[i])
    try:
        random_rec = random.choice(filter)
        print(random_rec)
        filter.clear()
    #Removes error when user-specified word is not in track name array
    except:
        print("No relevant tracks found in the USA Top 50. Please try again and input a different word.")

def menu():
    global number
    global name
    global score
    print("Welcome to USA Top 50 Song Recommender!")
#Creates an infinite loop to allow the user to continue using the program
while True:
    print("""Menu:
        1. recommend song based on chart position
        2. recommend song based on artist name
        3. recommend song based on popularity score
        4. recommend song based on relevant word in song title""")
    option = input("Please select a menu option number (1/2/3/4): ")
    if option == "1" :
        number = int(input("Select a minimum chart position number (Ex: 20 means a song in the Top 20 USA): "))
        top_songs(number)
    elif option == "2" :
        name = input("Select an artist: ")
        artist_pick(name)
    elif option == "3" :
        score = int(input("Select a minimum chart popularity score : "))
        popular(score)
    elif option == "4":
        title = input("Please enter a word in song title: ") + " "
        search_track(title)
    end_loop = input("Would you like to find another song recommendation? (yes/no): ")
    if end_loop == "yes":
        continue
    elif end_loop == "no":
        break


#Main
menu()


#Source of Information
#URL: https://code.org/en-US
#URL: https://docs.google.com/spreadsheets/d/1AdzaLXq3KAmQaxGrkn2fYTByTsRxS1lfcVjglrXQA5g/edit?gid=0#gid=0
#URL: https://open.spotify.com/

