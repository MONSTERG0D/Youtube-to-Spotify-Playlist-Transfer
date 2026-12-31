# YouTube to Spotify Playlist Transfer

  A simple Python tool that helps you transfer songs from a YouTube playlist to Spotify automatically.

  Instead of searching for every song manually, this program finds matching tracks on Spotify and adds them to a new playlist.

## Features

  - Transfer songs from a YouTube playlist to Spotify.
  - Automatically search for matching Spotify tracks.
  - Create a new Spotify playlist.
  - Add songs automatically (100 tracks per batch).
  - Save songs that couldn't be found in `unmatched_songs.txt`.

## Requirements

  Before getting started, make sure you have:

  - Python 3.10 or newer.
  - A Spotify account.
  - A Spotify Developer application.
  - A YouTube playlist URL.

## Installation

  **1. Clone the repository**

  ```bash
  git clone YOUR_REPOSITORY_URL
  cd YouTube-to-Spotify-Playlist-Transfer
  ```

  **2. Install the required libraries**
  
  ```bash
  pip install yt-dlp spotipy python-dotenv
  ```

## Spotify Setup

  To allow the program to access your Spotify account:

  1. Visit the [Spotify Developer Dashboard](https://developer.spotify.com/dashboard).
  2. Create a new application.
  3. Copy your **Client ID** and **Client Secret**.
  4. Add this redirect URI to your application:

  ```text
  http://127.0.0.1:8888/callback
  ```

5. Create a file named `.env` in your project folder.

  Add your Spotify credentials:

  ```env
  SPOTIPY_CLIENT_ID=your_client_id
  SPOTIPY_CLIENT_SECRET=your_client_secret
  SPOTIPY_REDIRECT_URI=http://127.0.0.1:8888/callback
  ```

  Replace the placeholder values with your actual credentials.

## How to Use

  Run the program:

  ```bash
  python main.py
  ```

  You will be asked to enter:

  1. Your YouTube playlist URL.
  2. The name of your new Spotify playlist.

  That's it! The program will find the songs on Spotify and add the matching tracks to your new playlist.

## Output

  After the transfer, you will have:

  - **Spotify Playlist:** A new playlist containing the songs that were successfully matched.
  - **unmatched_songs.txt:** A list of songs that couldn't be found on Spotify.

## Limitations

  - Some songs might not be available on Spotify.
  - Spotify may return a different version or remix of a song.
  - The program automatically selects the first search result, so some matches may be incorrect.
  - Spotify API access and permissions may affect the transfer.

## Technologies Used

  - Python
  - yt-dlp
  - Spotipy
  - Spotify Web API
  - python-dotenv

## Security

  **Keep your Spotify credentials safe!**

  - Never upload your `.env` file to GitHub.
  - Never share your Client Secret.
  - Add `.env` and `.cache` to your `.gitignore` file.

## License
  This project is licensed under the MIT License.



EXPAMPLE :

## Example Output

```text
YouTube playlist URL: https://youtube.com/playlist?list=YOUR_PLAYLIST_ID
Enter Spotify playlist name: MINE

✓ Connected to Spotify!

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
       READING YOUTUBE PLAYLIST
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

✓ Found 103 videos.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
          SEARCHING SPOTIFY
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

[1/103] ✓ Love - Santali
[2/103] ✓ Mujer de Rizos - Chico cometa
[3/103] ✓ ...baby one more time - The Marías
[4/103] ✓ Shikayat - AUR
[5/103] ✓ Brutus - Em Beihold
[6/103] ✓ Red Flags - Tom Cardy
[7/103] ✓ A Man Without Love - Engelbert Humperdinck

...

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
          TRANSFER SUMMARY
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Total songs found       : 103
Successfully added      : 98
Could not find          : 5

✓ Playlist created successfully!

Unmatched songs saved to:
unmatched_songs.txt

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
                 DONE!
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```
