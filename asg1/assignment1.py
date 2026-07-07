# DO NOT ADD LIBRARIES/PACKAGES.
# If you want to cover additional error cases other than the given below,
# feel free to create a error message.

from random import choice


spotify = {
    1: {"artists": ["ROSÉ", "Bruno Mars"], "title": "APT.", "length": "2:49"},
    2: {"artists": ["Lady Gaga", "Bruno Mars"], "title": "Die With a Smile",
        "length": "4:11"},
    3: {"artists": ["Ed Sheeran"], "title": "Sapphire", "length": "2:59"},
    4: {"artists": ["Billie Eilish"], "title": "Birds of a Feather",
        "length": "3:30"},
    5: {"artists": ["Benson Boone"], "title": "Beautiful Things",
        "length": "3:00"},
    6: {"artists": ["Sabrina Carpenter"], "title": "Manchild",
        "length": "3:33"},
    7: {"artists": ["Alex Warren"], "title": "Ordinary", "length": "3:06"},
    8: {"artists": ["Billie Eilish"], "title": "Wildflower", "length": "4:21"},
    9: {"artists": ["Sabrina Carpenter"], "title": "Espresso",
        "length": "2:55"},
    10: {"artists": ["Lady Gaga"], "title": "Abracadabra", "length": "3:43"}
}


user_choice_question = "Enter what you would like to browse:\n \
                        \t1: A list of artists in the top 10 most played songs\n \
                        \t2: Song by ranking\n \
                        \t3: Songs by an artist\n \
                        \t4: Songs ordered by length\n \
                        \t0: Exit\n"

ranking_question = "Enter the ranking you're interested in (between 1 and 10): "
ranking_value_error = "Invalid input. Please enter a number."
ranking_range_error = "Ranking out of range."

artist_question = "Enter the name of the artist you're interested in: "
artist_error = "No songs were found by "

length_question = "Enter a number to view songs by length. (Positive: longest songs, Negative: shortest songs): "
length_value_error = "Invalid value. Please enter a number."

while True:
    print(user_choice_question)
    user_choice = input()

    if user_choice == '0':
        break

    if user_choice == '1':
        unique_artists = set() #make an empty set for artist names to get added to
        for item in spotify.values(): #goes through each value in the spotify dict, sets to var item
            for artist in item["artists"]: #iterates through list in nested dictionary
                unique_artists.add(artist) #adds value from "artist" key to unique_artist set

        print(", ".join(sorted(unique_artists))) #joins all artist names in alphabetical order
    
    if user_choice == '2':
        print(ranking_question) #ask question to user if choice is '2'
        ranking_choice = input() #set ranking_choice variable to value from input 
        try:
            ranking = int(ranking_choice) #make sure input is an int type
        except ValueError:
            print(ranking_value_error) #throw ValueError if 10>x<1
        else:
            if ranking < 1 or ranking > 10: #rank has to be within 1-10 range
                print(ranking_range_error)
            else:
                song = spotify[ranking] #ranking becomes key in spotify dict, set to song
                artists = ", ".join(song["artists"]) #join all artist names in song
                print(f"{ranking}: {song['title']} by {artists}")
    
    if user_choice == '3':
        print(artist_question)
        artist_choice = input()

        found = False #keeps loop false until correct artist is found
        for ranking, song in spotify.items(): #flag tracking if song was found in spotify dict
            artist_names = [artist.lower() for artist in song["artists"]] #.lower() makes it case insensitive, to match to value
            if artist_choice.lower() in artist_names: #finding in artist_names list
                print(f"{ranking}: {song['title']}") #print out ranking (key) and title from matched artist
                found = True #atleast one match printed out

        if not found:
            print(artist_error + artist_choice)

    if user_choice == '4':
        print(length_question)
        length_choice = input()
        try:
            length = int(length_choice) 
        except ValueError:
            print(length_value_error) #input has to be an integer
        else:
            def to_seconds(time_str): #definition of turning min:sec to seconds
                minutes, seconds = time_str.split(":") #string is split of :
                return int(minutes) * 60 + int(seconds) #math to turn into total seconds

            songs = list(spotify.values()) # set songs to inner dict values from spotify dict
            songs.sort(key=lambda song: to_seconds(song["length"]), 
                       reverse=(length > 0))

            for song in songs[:abs(length)]:
                artists = ", ".join(song["artists"])
                seconds = to_seconds(song["length"])
                print(f"{song['title']} by {artists} ({seconds} seconds)")
