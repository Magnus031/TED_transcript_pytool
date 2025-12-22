import http.cookiejar
from requests import Session
from youtube_transcript_api import YouTubeTranscriptApi

class TEDScraper:
    """
    @Description:
    This is a class to generate full text transcripts for TED talks given a YouTube video ID.
    @Attributes:
    - video_id: The YouTube video ID of the TED talk.
    """
    def __init__(self, video_id, cookie_path=None):
        self.video_id = video_id
        self.cookie_path = cookie_path

    """
    @Description:
    This method generates a full text transcript for the TED talk associated with the given video ID.
    """
    def generate_ted_full_text(self):
        # create a Session instance
        session = Session()
        # Load Netscape form Cookies
        cookie_jar = http.cookiejar.MozillaCookieJar(self.cookie_path)
        try:
            cookie_jar.load(ignore_discard = True, ignore_expires = True)
            session.cookies.update(cookie_jar)
            print("Cookies loaded successfully")
        except Exception as e:
            print(f"failed to load cookie as {e}")
        
        try:
            print(f"Fetching transcript for {self.video_id}...")
            ytt_api = YouTubeTranscriptApi(http_client = session)
            transcript = ytt_api.fetch(self.video_id, languages = ['en'])

            full_text = " ".join([snippet.text.replace('\n', ' ') for snippet in transcript])
            print(full_text)
            
            # TODO we here will add a LLM to format the text better for reading.
            return full_text
        
        except Exception as e:
            print(f"An error occurred: {e}")
