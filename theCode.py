#from flask import Flask
import spotipy
from spotipy.oauth2 import SpotifyOAuth
import json
import re
import time

#api variables
ClientID = "b135166b7cec4643a30458b7e5d5414f"
ClientSecret = "25ef8480819d45ff9bcb36de728b1e58"
redirectURL = "http://localhost:5000/callback"

#required scope
scope = "playlist-read-private" #experiment with this

#authenticate with spotify and make API call!
apiCall = spotipy.Spotify(auth_manager=SpotifyOAuth(
        client_id = ClientID,
        client_secret = ClientSecret,
        redirect_uri = redirectURL,
        scope = scope
))

#results = apiCall.current_user_playlists()
#for playlist in results['items']:
    #print(f"Playlist Name: {playlist['name']}, ID: {playlist['id']}")

limitVar = 50
offsetVar = 0
totalSearch = 1000
theQuery = "gym metal" # This is what search query the program looks for!

#for playlist in results['items']:
    #print(f"Playlist Name: {playlist['name']}, ID: {playlist['id']}")
#print(json.dumps(results, indent = 4)) #prints the whole json file


#this where we store tha shit
name_list = []
ig_list = []
email_list = []
link_list = []

sleeptime = 0.1
while offsetVar < totalSearch:
    results = apiCall.search(q=theQuery, type="playlist", limit=limitVar, offset = offsetVar)
    playlists = results["playlists"]["items"]
    if results and results.get("playlists") and results["playlists"].get("items"):
        for playlist in playlists:
            if playlist is None:
                continue #skips null playlists
            #print(f"Name: {playlist['name']}")
            #print(f"Owner: {playlist['owner']['display_name']} ({playlist['owner']['id']})")
            #print(f"Tracks: {playlist['tracks']['total']}")
            #print(f"Link: {playlist['external_urls']['spotify']}")
            #print(f"Description: {playlist['description']}")

            desc = playlist.get("description", "")
            #extract contact info
            igs = re.findall(r"@[\w.]+", desc)
            emails = re.findall(r"[a-zA-Z0-9.%+-]+@[a-zA-Z0-9.-]+\.[a-zA-z]{2,}", desc)
            link = playlist['external_urls']['spotify']
            name = playlist['name']
            if igs or emails:
                print(desc)

            if igs:
                print(f"Instagram(s): {igs}")
                ig_list.extend(igs)
                link_list.append(link)
                name_list.append(name)
            if emails:
                print(f"Email(s): {emails}")
                email_list.extend(emails)
                link_list.append(link)
                name_list.append(name)

            #print("----")
    else:
        print("No playlist found")
        sleeptime = 0

    offsetVar += 50
    time.sleep(sleeptime)

#turn the lists we made into a set, and then back into a list to remove dupes.
print("\nINSTAGRAMS:\n")
unique_igs = list(set(ig_list)) 
for ig in unique_igs:
    print(ig)

print("\nEMAILS:\n")
unique_emails = list(set(email_list)) 
for email in unique_emails:
    print(email)

print("\nPLAYLIST NAMES:\n")
unique_names = list(set(name_list)) 
for name in unique_names:
    print(name)

print("\nLINKS:\n")
unique_links = list(set(link_list)) 
for link in unique_links:
    print(link)


'''
print("INSTAGRAMS:")
for ig in ig_list:
    print(ig)
print("\nEMAILS:")
for email in email_list:
    print(email)
print("\nLINKS:")
for link in link_list:
    print(link)
print("\nPLAYLIST NAMES:")
for name in name_list:
    print(name)  
'''