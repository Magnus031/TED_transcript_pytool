import http.cookiejar
from requests import Session
from youtube_transcript_api import YouTubeTranscriptApi
from fpdf import FPDF

def generate_ted_pdf(video_id, output_filename="TED_Transcript.pdf"):
    # create a Session instance
    session = Session()
    # Load Netscape form Cookies
    cookie_jar = http.cookiejar.MozillaCookieJar('cookies.txt')
    try:
        cookie_jar.load(ignore_discard=True, ignore_expires=True)
        session.cookies.update(cookie_jar)
        print("Cookies loaded successfully")
    except Exception as e:
        print(f"failed to load cookie as {e}")
    
    try:
        # 1. Fetch the transcript
        print(f"Fetching transcript for {video_id}...")
        ytt_api = YouTubeTranscriptApi(http_client=session)
        transcript = ytt_api.fetch(video_id, languages=['en'])
        
        # 2. Setup PDF to get an PDF Object
        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("helvetica", size=12)
        
        # Add a Title
        pdf.set_font("helvetica", style='B', size=16)
        pdf.cell(200, 10, text=f"TED Talk Transcript: {video_id}", ln=True, align='C')
        pdf.ln(10) # Line break
        
        # 3. Process and Write Text
        pdf.set_font("helvetica", size=11)
        # for entry in transcript:
        #     # Format: [00:12] Text content
        #     start_time = int(entry['start'])
        #     minutes = start_time // 60
        #     seconds = start_time % 60
        #     timestamp = f"[{minutes:02d}:{seconds:02d}]"
            
        #     text = f"{timestamp} {entry['text']}"
        #     # multi_cell handles text wrapping automatically
        #     pdf.multi_cell(0, 8, text=text)
        
        for snippet in transcript:
            print(snippet.text)
        
        # 4. Save
        pdf.output(output_filename)
        print(f"Success! Saved to {output_filename}")

    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    # Example: For https://www.youtube.com/watch?v=iCvmsMzlF7o
    # The ID is 'iCvmsMzlF7o'
    vid = input("Enter the YouTube Video ID from the TED talk: ")
    generate_ted_pdf(vid)