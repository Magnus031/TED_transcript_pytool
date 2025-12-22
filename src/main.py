from scraper import TEDScraper
from formatter import TranscriptFormatter
from generator import FileGenerator

# here we define some global paths
pdf_dir = "../transcripts/"
cookie_path = "../cookies.txt"

def run_pipeline(video_id, cookie_path, pdf_dir):
    # 1. Scraping
    scraper = TEDScraper(video_id, cookie_path=cookie_path)
    raw_text = scraper.generate_ted_full_text()
    
    # 2. Formatting (AI Layer)
    formatter = TranscriptFormatter(raw_text)
    formatted_md = formatter.format_text()
    
    if formatted_md:
        # 3. Generating Files
        generator = FileGenerator(pdf_dir, video_id)
        generator.save_markdown(formatted_md)
        generator.save_pdf()
        print("✅ Task Completed!")


def main():
    # Example video ID for testing
    sample_video_id = input("Enter the YouTube video ID of the TED talk: ")
    run_pipeline(sample_video_id, cookie_path, pdf_dir)
    
main()