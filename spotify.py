from spotipy.oauth2 import SpotifyClientCredentials, SpotifyOAuth
import spotipy
import pandas as pd
import matplotlib.pyplot as plt
import re

sp = spotipy.Spotify(auth_manager=SpotifyClientCredentials
    (client_id='a23ef3893101454080c8f2fe5ba04ac7',
     client_secret='a9f2506448e84965bf3791d8cb0231ee'
))

track_url = "https://open.spotify.com/track/003vvx7Niy0yvhvHt4a68B"

track_id = re.search(r'track/([a-zA-Z0-9]+)', track_url).group(1)

track = sp.track(track_id)
print(track)

track_data =  {
    'Track Name': track['name'],
    'Artist': track['artists'][0]['name'],
    'Album': track['album']['name'],
    'Popularity': track['popularity'],
    'Duration (minutes)': track['duration_ms']/60000
}
print(f"\nTrack: {track_data["Track Name"]}")
print(f"Artist: {track_data["Artist"]}")
print(f"Album: {track_data["Album"]}")
print(f"Popularity: {track_data["Popularity"]}")
print(f"Duration: {track_data['Duration (minutes)']:.2f}minutes")

#convert metadata into data frame
df = pd.DataFrame([track_data])
print("\nTrack Data as DataFrame:")
print(df)

#save metadata into CSV
df.to_csv(path_or_buf='spotify_track_data.csv', index=False)


features = ['Popularity', 'Duration (minutes)']
values = [track_data['Popularity'], track_data['Duration (minutes)']]

plt.figure(figsize=(8,5))
plt.bar(features, values, color='skyblue', edgecolor='black')
plt.title(f"Track Metadata for {track_data['Track Name']}")
plt.ylabel("Value")
plt.show()