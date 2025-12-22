class FileGenerator:
    def __init__(self, filedir, video_id, font_path="../fonts/arial_unicode.ttf"):
        # We use the default font path, can be customized
        self.font_path = font_path
        self.filedir = filedir
        self.video_id = video_id

    def save_markdown(self, content):
        with open(f"{self.filedir}/{self.video_id}.md", "w", encoding="utf-8") as f:
            f.write(content)

    def save_pdf(self):
        # Here we specify the font used to support Unicode characters
        font_name = "Arial Unicode MS"
        pandoc_cmd = f'pandoc {self.filedir}/{self.video_id}.md -o {self.filedir}/{self.video_id}.pdf --pdf-engine=xelatex -V mainfont="{font_name}"'
        import os
        os.system(pandoc_cmd)

