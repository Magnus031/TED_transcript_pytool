# TED_transcript_pytool🚀

## Description
A Python tool to fetch transcripts from TED Talks and generate PDF files.

**Now the script is able to fetch transcripts from YouTube videos using the YouTube API only with the full_text without any formatting**

## How to Use

TODO

## File Structure

```plaintext
.
├── cookies.txt             # your YouTube cookies file
├── fonts                   # your custom fonts
│   ├── arial_unicode.ttf
│   └── example.ttf
├── main.py                 # main script to run
├── photo                   # photo src for README.md
│   ├── p1.png
│   └── p2.png
├── README.md           
├── requirements.txt
└── transcripts             # output directory for generated PDFs
    ├── TED_Transcript_g3CvsPAF3_0.pdf
    └── test.pdf

```

### Q&A

**Q1: Why do I need to provide my YouTube cookies?**

A1: **Some network problem happened in some blocked regions**
Actually, this transcript fetching tool used `YouTubeTranscriptApi`, and some regions may use the magic website vpn to visit the YouTube website, but using the vpn directly fetching the transcript may be **blocked** by YouTube. So we need to provide **our own YouTube cookies** to bypass this restriction.

**Q1.1: How do I deal with this problem**

A1.1: **Manually inject cookies through `http_client`**
Although the library itself does not directly handle `cookies.txt`, it allows you to pass in a custom `http_client` (i.e. requests.Session object). We can load cookies into the Session first, and then pass this Session to the API.

**Q1.2: How can I get my YouTube cookies**

A1.2: **Use browser extensions to export cookies**

An extension like **Get cookies.txt LOCALLY** is your choice. You can get it from [here](https://chromewebstore.google.com/detail/get-cookiestxt-locally/cclelndahbckbenkjhflpdbgdldlbecc)

![p1](./photo/p1.png)

After you have installed it, you **can click the extension icon** when you are visiting YouTube, and **export the cookies to a file** named `cookies.txt`.

<img src="./photo/p2.png" alt="p2" width="200" style="display:block;margin:auto"/>

Then, place this `cookies.txt` file in the same directory as `main.py`.


## TODO

- [ ] Add support for custom fonts to handle special characters.

- [ ] Transform the full_text into formatted text

- [ ] Complete the README.md file with more details

- [ ] Add an LLM function for summarizing articles 