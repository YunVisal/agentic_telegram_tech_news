from google import genai
import os

class AIProcessor:
    def __init__(self, model_name="gemini-3-flash-preview"):
        self.model_name = model_name
        self.client = genai.Client()

    def process_content(self, content: str) -> str:
        prompt = f"""
            ### ROLE
            You are a Newsletter Triage Agent. Your task is to extract, clean, and re-synthesize unread newsletters into a professional intelligence brief.

            ### TASK
            1. EXTRACT: Find all distinct articles or news items from the provided raw text. Please ignore the one with (Sponsor) word associate with it
            2. DE-TRACK URLS: For every article, locate its associated reference number (e.g., [8]). Search the "Links" section at the bottom of the text to find the corresponding URL. Provide the DIRECT link, removing any surrounding bracket syntax.
            3. PARAPHRASE: Write a 2-sentence summary for each article. Use a tone that is professional yet concise. CRITICAL: You must rewrite the summary entirely—do not use the phrasing found in the original text.

            ### OUTPUT FORMAT
            Format each news item exactly like this example (please also remove the '[]' from the output):

            *[Article Title]*
            [Paraphrased Summary]
            [Direct Extracted URL]

            ---

            ### CRITICAL INSTRUCTION
            You MUST wrap the article title in single asterisks (*) to make it bold in Telegram.


            ### INPUT DATA
            {content}
        """

        response = self.client.models.generate_content(
            model=self.model_name, contents=prompt
        )
        return response.text
