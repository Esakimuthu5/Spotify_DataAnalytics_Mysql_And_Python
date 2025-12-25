from spotipy.oauth2 import SpotifyClientCredentials, SpotifyOAuth
import spotipy
import pandas as pd
import matplotlib.pyplot as plt
import re
import mysql.connector
sp = spotipy.Spotify(auth_manager=SpotifyClientCredentials
    (client_id='a23ef3893101454080c8f2fe5ba04ac7',
     client_secret='a9f2506448e84965bf3791d8cb0231ee'
))

db_config = {
    'host': 'localhost',
    'user': 'root',
    'password': 'esakim1906!?',
    'database': 'spotify_db'
}

connection = mysql.connector.connect(**db_config)
cursor = connection.cursor()

track_url = "https://open.spotify.com/track/003vvx7Niy0yvhvHt4a68B"


track_id = re.search(r'track/([a-zA-Z0-9]+)', track_url).group(1)

track = sp.track(track_id)

track_data = {
    'Track Name': track['name'],
    'Artist': track['artists'][0]['name'],
    'Album': track['album']['name'],
    'popularity': track['popularity'],
    'Duration minutes': track['duration_ms'] /60000,
}

insert_query = """
INSERT INTO spotify_tracks (track_name, artist, album, popularity, duration_minutes)
VALUES (%s, %s, %s, %s, %s)
"""


cursor.execute(insert_query, params=
    (track_data['Track Name'],
     track_data['Artist'],
     track_data['Album'],
     track_data['popularity'],
     track_data['Duration minutes']

))
connection.commit()


print(f"Track '{track_data['Track Name']}' by {track_data['Artist']} inserted into the database.")
cursor.close()
connection.close()
