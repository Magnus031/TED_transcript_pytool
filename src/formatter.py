import os
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class TranscriptFormatter:
    def __init__(self, text):
        self.api_key = os.getenv("DEEPSEEK_API_KEY")
        self.base_url = "https://api.deepseek.com/v1"
        # Here we store the raw text to be formatted
        self.text = text

        if not self.api_key:
            raise ValueError("DEEPSEEK_API_KEY not found in .env file")
            
        self.client = OpenAI(api_key=self.api_key, base_url=self.base_url)

    def format_text(self):
        """
        将原始文本发送给 DeepSeek 进行美化排版
        """
        # 构建一个高质量的 System Prompt 决定了输出的上限
        system_prompt = (
            "You are a professional editor and English learning expert. "
            "Your goal is to transform messy TED transcripts into structured, "
            "highly readable Markdown study notes."
        )

        # User Prompt 包含具体的排版指令
        user_prompt = f"""
Please format the following raw transcript into a structured Markdown document. 

### Requirements:
1. **Structure**: Add a descriptive # Title and ## Section Headings based on content.
2. **Paragraphs**: Break the long text into logical paragraphs (6-8 sentences each).
3. **Emphasis**: Use **bold** for key concepts, technical terms, and 1-2 core sentences per section.
4. **Accuracy**: Correct obvious punctuation errors from speech-to-text but do not change the speaker's original meaning.
5. **Output**: Return ONLY the Markdown text, no conversational filler.

---
Raw Transcript:
{self.text}
"""

        try:
            print("🚀 Sending request to DeepSeek API...")
            response = self.client.chat.completions.create(
                model="deepseek-chat", # 或者使用 deepseek-reasoner (R1) 如果你想要更强的逻辑
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt},
                ],
                stream=False,
                temperature=0.7 # 适中的随机性，保证排版有灵活性但不乱造
            )
            
            formatted_md = response.choices[0].message.content
            return formatted_md

        except Exception as e:
            print(f"❌ Error during API call: {e}")
            return None
        
