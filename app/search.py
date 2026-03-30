from yt_dlp import YoutubeDL
from typing import List, Dict, Any


def search_youtube(query: str, max_results: int = 10) -> List[Dict[str, Any]]:
    opts = {
        "quiet": True,
        "no_warnings": True,
        "skip_download": True,
        "extract_flat": True,
    }

    with YoutubeDL(opts) as ydl:
        data = ydl.extract_info(
            f"ytsearch{max_results}:{query}",
            download=False
        )

    results = []
    for entry in data.get("entries", []):
        if not entry:
            continue
        thumbnails = entry.get("thumbnails") or []
        thumb_url = thumbnails[-1].get("url") if thumbnails else None

        results.append({
            "id": entry.get("id", ""),
            "title": entry.get("title", "Unknown Title"),
            "url": f"https://www.youtube.com/watch?v={entry.get('id', '')}",
            "channel": entry.get("uploader") or entry.get("channel", "Unknown Channel"),
            "duration": entry.get("duration"),
            "thumbnail": thumb_url,
            "view_count": entry.get("view_count"),
        })

    return results
