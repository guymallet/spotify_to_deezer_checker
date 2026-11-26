This is a quick script used to check if the songs on a Spotify playlist are also available on Deezer.

## How to run:

Dependencies:

 - `spotipy`
 - `requests`

Both can be installed by running `pip install spotipy requests`

You will also need to create an API key on the [Spotify Developer Dashboard](https://developer.spotify.com/dashboard)

Create a `.env` file with the following variables:

```
SPOTIPY_CLIENT_ID=your_client_id
SPOTIPY_CLIENT_SECRET=your_client_secret
SPOTIPY_REDIRECT_URI=your_redirect_uri
PLAYLIST_URL=the_url_of_the_playlist_to_check
```

You can now run the script using `make run`:

The terminal will prompt you to click on a link and paste the URL you are redirected to.