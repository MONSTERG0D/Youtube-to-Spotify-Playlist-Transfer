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

  YouTube playlist URL: https://youtube.com/playlist?list=PFIHDSIUFRoXR544fVPPZhJHjiodfsneeajk544a
  Enter Spotify playlist name: MINE

  Connected to Spotify!

  Reading YouTube playlist...
  Deprecated Feature: Support for Python version 3.9 has been deprecated. Please update to Python 3.10 or above
  Found 103 videos.

  Searching Spotify...

  [1/103] FOUND: Love - Santali
  [3/103] FOUND: Mujer de Rizos - Chico cometa
  [4/103] FOUND: ...baby one more time - The Marías
  [5/103] FOUND: Shikayat - AUR
  [6/103] FOUND: Brutus - Em Beihold
  [7/103] FOUND: Red Flags (feat. Montaigne) - Tom Cardy
  [8/103] FOUND: A Man Without Love - Engelbert Humperdinck
  [9/103] FOUND: Zara Zara Behekta Hai - Mannara Chopra
  [10/103] FOUND: Kiss Kiss Kiss - AKASAKI
  [11/103] FOUND: Feel Good Inc. - Gorillaz
  [12/103] FOUND: Nadi - Hardbone boy
  [13/103] FOUND: Savariya Parnaye - Divana
  [14/103] FOUND: Sundar Gori - SAZ
  [15/103] FOUND: Mayabono Biharini - Somlata Acharyya Chowdhury
  [16/103] FOUND: Tomake Chai - Arijit Singh
  [17/103] FOUND: Bam Lehri - Rhymster
  ....
& So on ....
