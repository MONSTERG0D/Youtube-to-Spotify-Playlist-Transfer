
import os
import re
import yt_dlp
import spotipy

from dotenv import load_dotenv
from spotipy.oauth2 import SpotifyOAuth

load_dotenv()

# ---------------- CONFIGURATION ----------------

YOUTUBE_PLAYLIST = input("Paste YouTube playlist URL: ")
PLAYLIST_NAME = input("Enter Spotify playlist name: ")

# ------------------------------------------------

# 1. CONNECT TO SPOTIFY

sp = spotipy.Spotify(
    auth_manager=SpotifyOAuth(
        scope="playlist-modify-private",
        redirect_uri=os.getenv("SPOTIPY_REDIRECT_URI"),
        open_browser=True
    )
)

user_id = sp.current_user()["id"]

print("\nConnected to Spotify!")


# 2. EXTRACT YOUTUBE PLAYLIST

ydl_options = {
    "extract_flat": True,
    "quiet": True,
    "ignoreerrors": True
}

print("\nReading YouTube playlist...")

with yt_dlp.YoutubeDL(ydl_options) as ydl:
    playlist = ydl.extract_info(
        YOUTUBE_PLAYLIST,
        download=False
    )

entries = playlist.get("entries", [])

print(f"Found {len(entries)} videos.")


# 3. SEARCH FOR SONGS ON SPOTIFY

matched_tracks = []
unmatched_tracks = []

print("\nSearching Spotify...\n")

for index, video in enumerate(entries, start=1):

    if not video:
        continue

    title = str(video.get("title") or "").strip()

    if not title:
        continue

    clean_title = re.sub(
        r"\(official.*?\)|\[official.*?\]|"
        r"\(lyrics?\)|\[lyrics?\]|"
        r"\(audio\)|\[audio\]",
        "",
        title,
        flags=re.IGNORECASE
    ).strip()

    try:
        result = sp.search(
            q=clean_title,
            type="track",
            limit=5
        )

        tracks = result["tracks"]["items"]

        if tracks:

            track = tracks[0]

            matched_tracks.append(track["uri"])

            print(
                f"[{index}/{len(entries)}] "
                f"FOUND: {track['name']} - "
                f"{track['artists'][0]['name']}"
            )

        else:

            unmatched_tracks.append(title)

            print(
                f"[{index}/{len(entries)}] "
                f"NOT FOUND: {title}"
            )

    except Exception as e:

        unmatched_tracks.append(title)

        print(f"ERROR: {title} | {e}")


# 4. CREATE ONE SPOTIFY PLAYLIST

print("\nCreating Spotify playlist...")

spotify_playlist = sp._post(
    "me/playlists",
    payload={
        "name": PLAYLIST_NAME,
        "description": "Transferred from YouTube",
        "public": False
    }
)

playlist_id = spotify_playlist["id"]

print("Playlist created successfully!")
print("Playlist ID:", playlist_id)


# 5. ADD ALL SONGS TO THE SAME PLAYLIST

print("\nAdding songs to Spotify...")

total_tracks = len(matched_tracks)

for i in range(0, total_tracks, 100):

    batch = matched_tracks[i:i + 100]

    sp._post(
        f"playlists/{playlist_id}/items",
        payload={
            "uris": batch
        }
    )

    print(
        f"Batch {i // 100 + 1} completed: "
        f"Songs {i + 1} to {i + len(batch)}"
    )


# 6. SAVE UNMATCHED SONGS

with open(
    "unmatched_songs.txt",
    "w",
    encoding="utf-8"
) as file:

    file.write("\n".join(unmatched_tracks))


# 7. FINAL REPORT

print("\n================================")
print("TRANSFER COMPLETE!")
print("================================")

print("Matched songs:", len(matched_tracks))
print("Unmatched songs:", len(unmatched_tracks))

print(
    "Spotify playlist:",
    f"https://open.spotify.com/playlist/{playlist_id}"
)

print("Unmatched songs saved to unmatched_songs.txt")
