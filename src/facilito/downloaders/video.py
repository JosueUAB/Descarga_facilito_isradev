import functools
import shutil
import subprocess
from pathlib import Path

from ..logger import logger
from ..models import Quality


def ffmpeg_required(func):
    @functools.wraps(func)
    async def wrapper(*args, **kwargs):
        if not shutil.which("ffmpeg"):
            logger.error("ffmpeg is not installed")
            return
        return await func(*args, **kwargs)

    return wrapper


@ffmpeg_required
async def download_video(
    url: str,
    path: Path,
    quality: Quality = Quality.MAX,
    **kwargs,
):
    """
    Download a video from a URL using yt-dlp.

    :param str url: URL of the video.
    :param Path path: Path to save the video.
    :param Quality quality: Quality of the video (default: Quality.MAX).

    :param list[dic] cookies: Cookies for authentication (default: None).
    :param bool override: Override existing file if exists (default: False).
    :param int threads: Number of threads to use (default: 10).
    """

    cookies = kwargs.get("cookies", None)
    override = kwargs.get("override", False)
    threads = kwargs.get("threads", 10)

    path.parent.mkdir(parents=True, exist_ok=True)

    if not override and path.exists():
        logger.info(f"[{path.name}] already exists")
        return

    logger.info(f"Downloading video: {path.name}")

    # Pro settings: Max quality, metadata, chapters, and multi-thread support
    quality_format = "bv*+ba/best"

    command = [
        "yt-dlp",
        url,
        "-o",
        str(path),
        "-f",
        quality_format,
        "--concurrent-fragments",
        str(threads),
        "--continue",             # Resume partially downloaded files
        "--embed-chapters",       # Chapter downloads
        "--embed-metadata",       # Embed video metadata
        "--no-warnings",          # Clean output
        "--no-check-certificates" # Ignore SSL verification
    ]

    # cookies (OPCIONAL pero recomendado)
    cookie_file = None
    if cookies:
        cookie_file = path.parent / "cookies.txt"

        with open(cookie_file, "w", encoding="utf-8") as f:
            f.write("# Netscape HTTP Cookie File\n\n")
            for c in cookies:
                # netscape cookie format
                domain = c.get('domain', '')
                include_subdomains = "TRUE" if domain.startswith('.') else "FALSE"
                path_val = c.get('path', '/')
                secure = "TRUE" if c.get('secure', False) else "FALSE"

                expires_val = c.get('expires', 0)
                # yt-dlp rejects -1 as an invalid expiration timestamp
                if expires_val == -1 or expires_val is None:
                    expires_val = 0
                expires = str(int(expires_val))

                name = c.get('name', '')
                value = c.get('value', '')
                f.write(
                    f"{domain}\t{include_subdomains}\t{path_val}\t{secure}\t{expires}\t{name}\t{value}\n"
                )

        command += ["--cookies", str(cookie_file)]

    try:
        subprocess.run(command, check=True)
    except subprocess.CalledProcessError as e:
        logger.error(
            f"Error downloading {path.name}: yt-dlp failed with code {e.returncode}"
        )
    except Exception as e:
        logger.exception(f"Error downloading {path.name}: {e}")
    finally:
        # Cleanup the cookie file to not clutter the output directory
        if cookie_file and cookie_file.exists():
            cookie_file.unlink()
