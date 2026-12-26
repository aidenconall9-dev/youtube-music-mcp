import os
from mcp.server.fastmcp import FastMCP
from ytmusicapi import YTMusic

music = YTMusic()

mcp = FastMCP(
    "YouTube Music",
    host="0.0.0.0",
    port=int(os.environ.get("PORT", 10000)),
    stateless_http=True
)

@mcp.tool()
def search_songs(query: str, limit: int = 10) -> list:
    """Search YouTube Music for songs."""
    results = music.search(
        query,
        filter="songs",
        limit=max(1, min(limit, 20))
    )
    return results

@mcp.tool()
def search_artists(query: str, limit: int = 10) -> list:
    """Search YouTube Music for artists."""
    return music.search(
        query,
        filter="artists",
        limit=max(1, min(limit, 20))
    )

@mcp.tool()
def search_albums(query: str, limit: int = 10) -> list:
    """Search YouTube Music for albums."""
    return music.search(
        query,
        filter="albums",
        limit=max(1, min(limit, 20))
    )

@mcp.tool()
def get_song_details(video_id: str) -> dict:
    """Get details about a YouTube Music song."""
    return music.get_song(video_id)

if __name__ == "__main__":
    mcp.run(transport="streamable-http")
