"""Build a poster collage and push it as the Primary image for a Jellyfin library
(Movies / TV / Books / Music). Movies and TV draw a random sample from the whole
library; Books and Music draw from the most recently added titles.

Runs once per invocation; repeat runs are scheduled by MindAttic.Scheduler's
JellyFinPoster.Refresh WatchDog job, not by a task this project registers itself."""
import base64
import hashlib
import logging
import os
import random
import sys
from io import BytesIO

import requests
from dotenv import load_dotenv
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageStat

import vault

load_dotenv()

if "--write-settings-manifest" in sys.argv:
    vault.import_env_once()
    print(vault.write_manifest())
    sys.exit(0)

LOG_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "jellyfin_poster.log")
log_handlers = [logging.FileHandler(LOG_PATH, encoding="utf-8")]
if sys.stdout is not None:  # pythonw.exe has no console, so sys.stdout/stderr are None
    log_handlers.append(logging.StreamHandler())
logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s", handlers=log_handlers)
log = logging.getLogger("jellyfin-poster")

POSTER_W, POSTER_H = 500, 750
GRID_COLS, GRID_ROWS = 5, 2
MIN_POSTERS = 3
FETCH_MULTIPLIER = 3  # extra headroom so duplicate-artwork/broken items don't shrink the grid


# Settings and the Jellyfin key come from MindAttic Vault (edit them in MindAttic.Vault.Desktop);
# today's .env values are imported on the first run and stay a fallback without Vault.
vault.import_env_once()
JF_URL, JF_API_KEY, LIBRARY_NAMES = vault.resolve()
for _name, _value in (("Jellyfin server URL (JF_URL)", JF_URL), ("Jellyfin key (JF_API_KEY)", JF_API_KEY)):
    if not _value:
        log.error("Missing %s: set it in MindAttic Vault (JellyFinPoster tab / Keys tab) or .env", _name)
        sys.exit(1)

MEDIA = {
    "movies": {
        "item_type": "Movie",
        "label": "MOVIES",
        "collection_type": "movies",
        "library_name": LIBRARY_NAMES["movies"],
        "whole_library": True,
    },
    "tvshows": {
        "item_type": "Series",
        "label": "TV",
        "collection_type": "tvshows",
        "library_name": LIBRARY_NAMES["tvshows"],
        "whole_library": True,
    },
    "books": {
        "item_type": "Book",
        "label": "BOOKS",
        "collection_type": "books",
        "library_name": LIBRARY_NAMES["books"],
        "whole_library": False,
    },
    "music": {
        "item_type": "MusicAlbum",
        "label": "MUSIC",
        "collection_type": "music",
        "library_name": LIBRARY_NAMES["music"],
        "whole_library": False,
    },
}


FONT_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts", "NotoSans.ttf")


def get_font(size):
    if os.path.exists(FONT_PATH):
        font = ImageFont.truetype(FONT_PATH, size)
        try:
            font.set_variation_by_name("Bold")
        except (AttributeError, OSError):
            pass  # not a variable font, or variation unsupported -- use default weight
        return font

    for path in (
        "C:\\Windows\\Fonts\\arialbd.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "arial.ttf",
    ):
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def get_library_item_id(collection_type, display_name):
    url = f"{JF_URL}/Library/VirtualFolders"
    try:
        resp = requests.get(url, headers={"X-Emby-Token": JF_API_KEY}, timeout=20)
        resp.raise_for_status()
        folders = resp.json()
    except (requests.RequestException, ValueError) as e:  # ValueError: a non-JSON body
        log.error("Failed to query Jellyfin libraries: %s", e)
        return None

    # A folder matching both collection type and configured name wins outright, so two
    # libraries of the same type (e.g. Movies + 4K Movies) can be told apart. Otherwise fall
    # back to the first type match, then the first name match.
    type_match = None
    name_match = None
    for folder in folders:
        is_type_match = folder.get("CollectionType") == collection_type
        is_name_match = folder.get("Name") == display_name
        if is_type_match and is_name_match:
            return folder.get("ItemId")
        if is_type_match and type_match is None:
            type_match = folder
        if is_name_match and name_match is None:
            name_match = folder
    if type_match is not None:
        return type_match.get("ItemId")
    if name_match is not None:
        return name_match.get("ItemId")

    log.error("Could not find a %s library named %r on the Jellyfin server", collection_type, display_name)
    return None


def fetch_item_ids(library_item_id, item_type, limit, whole_library):
    url = f"{JF_URL}/Items"
    params = {
        "ParentId": library_item_id,
        "IncludeItemTypes": item_type,
        "Recursive": "true",
        "Limit": limit,
    }
    if whole_library:
        # Random sampling across every item in the library, not just the newest ones.
        params["SortBy"] = "Random"
    else:
        params["SortBy"] = "DateCreated"
        params["SortOrder"] = "Descending"
    try:
        resp = requests.get(url, headers={"X-Emby-Token": JF_API_KEY}, params=params, timeout=20)
        resp.raise_for_status()
        items = resp.json().get("Items", [])
    except (requests.RequestException, ValueError) as e:  # ValueError: a non-JSON body
        log.error("Failed to fetch items for library %s: %s", library_item_id, e)
        return None  # a request failure, distinct from an empty library ([])

    seen = set()
    item_ids = []
    for item in items:
        item_id = item.get("Id")
        if item_id and item_id not in seen:
            seen.add(item_id)
            item_ids.append(item_id)
    return item_ids


def fetch_item_poster(item_id):
    url = f"{JF_URL}/Items/{item_id}/Images/Primary"
    resp = requests.get(url, headers={"X-Emby-Token": JF_API_KEY}, timeout=20)
    resp.raise_for_status()
    return resp.content


def is_valid_image(image):
    stat = ImageStat.Stat(image.convert("RGB"))
    return max(stat.stddev) > 5  # rejects near-solid (blank/black/white) images


def draw_title_label(image, text):
    draw = ImageDraw.Draw(image)
    w, h = image.size
    max_text_width = w - 160  # keep margin on both sides so long titles (e.g. "HOME MOVIES") don't crowd the edges

    size = 300
    font = get_font(size)
    bbox = draw.textbbox((0, 0), text, font=font, stroke_width=12)
    tw = bbox[2] - bbox[0]
    while tw > max_text_width and size > 100:
        size -= 10
        font = get_font(size)
        bbox = draw.textbbox((0, 0), text, font=font, stroke_width=12)
        tw = bbox[2] - bbox[0]

    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    text_top = (h - th) // 2
    x = (w - tw) // 2 - bbox[0]
    y = text_top - bbox[1]

    banner_pad = 40
    banner = Image.new("RGBA", image.size, (0, 0, 0, 0))
    ImageDraw.Draw(banner).rectangle([0, text_top - banner_pad, w, text_top + th + banner_pad], fill=(0, 0, 0, 120))
    image.paste(banner, (0, 0), banner)

    draw.text((x, y), text, font=font, fill=(255, 255, 255, 255), stroke_width=12, stroke_fill=(0, 0, 0, 255))


class FetchFailed(Exception):
    """The library's item list could not be fetched (a server/network error, not an empty library)."""


def build_collage(media_key, library_item_id):
    info = MEDIA[media_key]
    max_needed = GRID_COLS * GRID_ROWS
    item_ids = fetch_item_ids(
        library_item_id, info["item_type"], max_needed * FETCH_MULTIPLIER, info["whole_library"]
    )
    if item_ids is None:
        raise FetchFailed(media_key)
    if not item_ids:
        log.warning("No items found for %s, skipping collage", media_key)
        return None

    random.shuffle(item_ids)

    posters = []
    seen_hashes = set()
    for item_id in item_ids:
        if len(posters) >= max_needed:
            break
        try:
            content = fetch_item_poster(item_id)
            content_hash = hashlib.md5(content).hexdigest()
            if content_hash in seen_hashes:
                log.info("Skipping item %s, duplicate poster image (same artwork as another item)", item_id)
                continue
            img = Image.open(BytesIO(content))
            img.load()
            if not is_valid_image(img):
                log.warning("Poster for item %s looks blank, skipping", item_id)
                continue
            seen_hashes.add(content_hash)
            fitted = ImageOps.fit(img.convert("RGBA"), (POSTER_W, POSTER_H), Image.Resampling.LANCZOS)
            posters.append(fitted)
        except Exception as e:
            log.warning("Skipping poster for item %s: %s", item_id, e)

    if len(posters) < MIN_POSTERS:
        log.warning("Only %d usable poster(s) for %s, skipping upload", len(posters), media_key)
        return None

    rows = -(-len(posters) // GRID_COLS)  # ceil division, so a partial batch doesn't leave dead rows
    canvas = Image.new("RGBA", (POSTER_W * GRID_COLS, POSTER_H * rows), (0, 0, 0, 0))
    for i, poster in enumerate(posters):
        canvas.paste(poster, ((i % GRID_COLS) * POSTER_W, (i // GRID_COLS) * POSTER_H))

    draw_title_label(canvas, info["label"])

    mask = Image.new("L", canvas.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0) + canvas.size, radius=60, fill=255)
    canvas.putalpha(mask)

    if not is_valid_image(canvas):
        log.error("Generated collage for %s looks blank, skipping upload", media_key)
        return None

    return canvas


def upload_library_image(item_id, image):
    """Returns False only when the upload was attempted and failed."""
    if image is None or item_id is None:
        return True

    # JPEG has no alpha, and convert("RGB") just drops it, which would bring back the
    # square corners under the rounded mask; flatten onto black so the rounding shows.
    flattened = Image.new("RGB", image.size, (0, 0, 0))
    flattened.paste(image, (0, 0), image if image.mode == "RGBA" else None)
    buffer = BytesIO()
    flattened.save(buffer, format="JPEG", quality=85)
    payload = base64.b64encode(buffer.getvalue())

    url = f"{JF_URL}/Items/{item_id}/Images/Primary"
    headers = {"X-Emby-Token": JF_API_KEY, "Content-Type": "image/jpeg"}

    try:
        resp = requests.post(url, headers=headers, data=payload, timeout=60)
        resp.raise_for_status()
        log.info("Updated primary image for library item %s", item_id)
        return True
    except requests.RequestException as e:
        log.error("Failed to upload image for %s: %s", item_id, e)
        return False


def run():
    """Refreshes every library; returns the keys of the libraries that failed.

    A library with too few usable posters is skipped on purpose (it keeps its image) and is
    not a failure. A failed library lookup, item fetch or upload is, so the caller can exit
    nonzero and the scheduled task's RestartCount retry fires.
    """
    log.info("Starting poster refresh")
    failed = []
    for media_key, info in MEDIA.items():
        item_id = get_library_item_id(info["collection_type"], info["library_name"])
        if item_id is None:
            failed.append(media_key)
            continue
        try:
            collage = build_collage(media_key, item_id)
        except FetchFailed:
            failed.append(media_key)
            continue
        if not upload_library_image(item_id, collage):
            failed.append(media_key)
    if failed:
        log.error("Poster refresh finished with failures: %s", ", ".join(failed))
    else:
        log.info("Poster refresh complete")
    return failed


if __name__ == "__main__":
    sys.exit(1 if run() else 0)
