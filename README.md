# TED_transcript_pytool

## Description
A Python tool to fetch transcripts from TED Talks and generate PDF files.


## File Structure

```plaintext
.
├── cookies.txt         # your YouTube cookies file
├── fonts               # your custom fonts
│   └── example.ttf     # here is an example font (actually not used)
├── main.py             # main script to run
├── README.md           # this readme file
├── requirements.txt    # required Python packages
└── transcripts         # output directory for generated PDFs
    └── test.pdf
```

### Q&A

**Q1: Why do I need to provide my YouTube cookies?**

A1: **Some network problem happened in some blocked regions**
Actually, this transcript fetching tool used `YouTubeTranscriptApi`, and some regions may use the magic website vpn to visit the YouTube website, but using the vpn directly fetching the transcript may be **blocked** by YouTube. So we need to provide **our own YouTube cookies** to bypass this restriction.

**Q1.1: How do I deal with this problem**

A1.1: **Manually inject cookies through `http_client`**
Although the library itself does not directly handle `cookies.txt`, it allows you to pass in a custom `http_client` (i.e. requests.Session object). We can load cookies into the Session first, and then pass this Session to the API.

