import sys
import yt_dlp

def download_audio(url, output_path='%(title)s.%(ext)s'):
    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': output_path,
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
        'noplaylist': True,
        'quiet': False,
        'no_warnings': True,
    }
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        print('Download and conversion complete.')
    except Exception as e:
        print(f'Error: {e}')

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print('Usage: python /Users/jayramsingh/Documents/yt-dlp-app.py https://www.youtube.com/watch?v=b9051yJs2a4')
        sys.exit(1)
    url = sys.argv[1]
    download_audio(url)