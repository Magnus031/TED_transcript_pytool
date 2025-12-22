import http.cookiejar
from requests import Session
from youtube_transcript_api import YouTubeTranscriptApi
from fpdf import FPDF

# Some custom form
pdf_dir = "./transcripts/"

def generate_ted_pdf(video_id, output_filename = "TED_Transcript.pdf"):
    # create a Session instance
    session = Session()
    # Load Netscape form Cookies
    cookie_jar = http.cookiejar.MozillaCookieJar('cookies.txt')
    try:
        cookie_jar.load(ignore_discard = True, ignore_expires = True)
        session.cookies.update(cookie_jar)
        print("Cookies loaded successfully")
    except Exception as e:
        print(f"failed to load cookie as {e}")
    
    try:
        # 1. Fetch the transcript
        print(f"Fetching transcript for {video_id}...")
        ytt_api = YouTubeTranscriptApi(http_client = session)
        transcript = ytt_api.fetch(video_id, languages = ['en'])
        
        # 2. we first put all the snippet.text into one paragraph
        full_text = " ".join([snippet.text.replace('\n', ' ') for snippet in transcript])
        print(full_text)
        
        # 2. Setup PDF to get an PDF object
        pdf = FPDF()
        pdf.add_page()
        pdf.add_font("ArialUnicode", "", "fonts/arial_unicode.ttf")
        pdf.set_font("ArialUnicode", size=12)

        # Add a Title
        pdf.set_font("ArialUnicode", size=16)
        pdf.cell(200, 10, text=f"TED Talk Transcript: {video_id}", align='C')
        pdf.ln(10) # Line break
        
        # 3. Process and Write Text
        pdf.set_font("ArialUnicode", size=11)
        
        pdf.multi_cell(w=0, h=8, text=full_text, align='J')
        
        # 4. Save
        pdf.output(pdf_dir + output_filename)
        print(f"Success! Saved to {output_filename}")

    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    # Example: For https://www.youtube.com/watch?v=iCvmsMzlF7o
    # The ID is 'iCvmsMzlF7o'
    
    # vid = input("Enter the YouTube Video ID from the TED talk: ")
    
    # default vid
    vid = "g3CvsPAF3_0"
    pdf_name = f"TED_Transcript_{vid}.pdf"
    generate_ted_pdf(vid, pdf_name)