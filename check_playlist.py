import re
import requests
import spotipy
import os
from spotipy.oauth2 import SpotifyOAuth

CLIENT_ID = os.getenv("SPOTIPY_CLIENT_ID")
CLIENT_SECRET = os.getenv("SPOTIPY_CLIENT_SECRET")
REDIRECT_URI = os.getenv("SPOTIPY_REDIRECT_URI")
PLAYLIST_URL = os.getenv("PLAYLIST_URL")


def extract_playlist_id(url):
  """Extracts the playlist ID from a Spotify playlist URL."""
  match = re.search(r"playlist/([a-zA-Z0-9]+)", url)
  if match:
    return match.group(1)
  raise ValueError("Invalid Spotify playlist URL format.")


def check_song_on_deezer(track_name, artist_name):
  """Queries Deezer's public search API to check if a track is available."""
  query = f"{track_name} {artist_name}"
  url = f"https://api.deezer.com/search?q={requests.utils.quote(query)}"

  try:
    response = requests.get(url)
    data = response.json()
    if "data" in data and len(data["data"]) > 0:
      return True, data["data"][0]["link"]
  except Exception as e:
    print(f"Error querying Deezer API: {e}")

  return False, None




def main():
  auth_manager = SpotifyOAuth(
      client_id=CLIENT_ID,
      client_secret=CLIENT_SECRET,
      redirect_uri=REDIRECT_URI,
      scope="playlist-read-private playlist-read-collaborative",
      open_browser=False,
  )
  sp = spotipy.Spotify(auth_manager=auth_manager)

  try:
    playlist_id = extract_playlist_id(PLAYLIST_URL)
  except ValueError as e:
    print(e)
    return


  print("Fetching tracks from the Spotify playlist...")
  results = sp.playlist_items(playlist_id)
  tracks = results["items"]

  while results["next"]:
    results = sp.next(results)
    tracks.extend(results["items"])

  print(
      f"Found {len(tracks)} tracks. Checking their availability on Deezer...\n"
  )

  available_count = 0
  missing_count = 0

  for idx, item in enumerate(tracks, 1):
    track = item.get("item") or item.get("track")
    if not track:
      continue

    track_name = track["name"]
    artist_name = track["artists"][0]["name"]

    is_available, deezer_link = check_song_on_deezer(track_name, artist_name)

    if is_available:
      print(
          f"[{idx}] [AVAILABLE] '{track_name}' by {artist_name} ->"
          f" {deezer_link}"
      )
      available_count += 1
    else:
      print(f"[{idx}] [MISSING]   '{track_name}' by {artist_name}")
      missing_count += 1

  print("\n--- Summary ---")
  print(f"Total Songs Checked: {len(tracks)}")
  print(f"Available on Deezer: {available_count}")
  print(f"Missing on Deezer: {missing_count}")


if __name__ == "__main__":
  main()