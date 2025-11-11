import spotipy
from spotipy.oauth2 import SpotifyOAuth

from private import CLIENT_ID, CLIENT_SECRET, REDIRECT_URI, SOURCE_PLAYLIST_ID, TARGET_PLAYLIST_ID
# ------------------ CONFIG ------------------
# Replace these with your own credentials from the Spotify Developer Dashboard

# EX favorites playlist is https://open.spotify.com/playlist/xxxyyyzzz
# EX then... then playlist  id is xxxyyyzzz

# Spotify scopes: modify playlists and read playlists
SCOPE = "playlist-read-private playlist-modify-private playlist-modify-public"


# --------------------------------------------

def main():
    sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
        client_id=CLIENT_ID,
        client_secret=CLIENT_SECRET,
        redirect_uri=REDIRECT_URI,
        scope=SCOPE
    ))

    print("Fetching all tracks from source playlist...")
    tracks = []
    results = sp.playlist_tracks(SOURCE_PLAYLIST_ID, limit=100, offset=0)
    tracks.extend(results['items'])

    # Fetch more tracks if the playlist is longer than 100
    while results['next']:
        results = sp.next(results)
        tracks.extend(results['items'])

    print(f"Total tracks fetched: {len(tracks)}")

    # Split tracks into chunks of 100
    chunks = [tracks[i:i + 100] for i in range(0, len(tracks), 100)]

    USER_ID = sp.current_user()['id']
    print(USER_ID)

    for i, chunk in enumerate(chunks, start=1):
        playlist_name = f"LikedSplitPlaylist{i}"
        print(f"\nCreating playlist: {playlist_name}")

        # Create a new playlist
        new_playlist = sp.user_playlist_create(
            user=USER_ID,
            name=playlist_name,
            public=False,
            description=f"Auto-generated split from {SOURCE_PLAYLIST_ID}, part {i}"
        )

        # Get track URIs for this chunk
        uris = [item['track']['uri'] for item in chunk if item['track']]

        # Add tracks to the new playlist
        sp.playlist_add_items(new_playlist['id'], uris)

        print(f"✅ Added {len(uris)} tracks to {playlist_name}")

    print("\nAll done! 🎶")


if __name__ == "__main__":
    main()