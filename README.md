# Spotify Transfer to Deezer Scripts


## Summary

Transferring spotify to  deezer is as simple as one click... if you like having your liked songs completely backwards or transferred by TumyMyMusic or Songshift.
I had to do some stupid things to make it work, here are the scripts if anyone else wants to follow along.

### My goal:
Deezer Favorites: I want it to be sorted correctly by "recently added" so that new songs go at the top. Simple.

### Previous Attempts:

Previous failed attempts with Songshift... I even bought a subscription :(

Failed attempt TuneMyMusic 1: Try transferring Spotify Liked to Deezer Favs - almost completely reversed order

Failed attempt TuneMyMusic 2: Create new Spotify Playlist completely inverse order of Liked
    Try transferring that to Deezer Favs - almost completely reversed order

Failed attempt TuneMyMusic 3: Create new Spotify Playlist identical to Liked Songs 
    Try transferring that to Deezer Favs - almost completely reversed order


## My Workaround Method:

0: Remove any currently scrambled favorites
- I have a really hackey playwright script to do this. May need some monitoring when it gets stuck.
- There are a million ways to improve it but I refuse to put any more work into something that should have been so easy
- deezerRemoveAllFavs.py

1: Split spotify liked into playlists of 100 using spotifySplitLikesIntoSmallPlaylists.py 
- These playlists have "most recent" on top and "oldest" on bottom
- These playlists will be numbered "LikedSplitPlaylistX" where X is most recent.
- LikedSplitPlaylist1 is most recent, and LikedSplitPlaylist14 is the oldest for me.

2: Add each playlist in REVERSE order (by hand)
- So LikedSplitPlaylist 14 is added first, then LikedSplitPlaylist13, ..... and finally you add LikedSplitPlaylist1
- New Transfer -> Spotify -> -> UNSELECT EVERYTHING -> Select LikesPlaylistX - > Select Move To Favorite Songs -> Save -> Transfer
- Can hit "back"-> "New Transfer" to avoid needing to find TuneMyMusic again 