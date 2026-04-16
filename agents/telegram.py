import requests
import json

class TelegramBroadcaster:
    def __init__(self, bot_token: str, chat_id: str):
        self.bot_token = bot_token
        self.chat_id = chat_id
        self.api_url = f"https://api.telegram.org/bot{self.bot_token}/sendMessage"

    def split_message(self, message: str, max_length: int = 4096) -> list[str]:
        """Splits a long message into chunks that fit within Telegram's max length."""
        if len(message) <= max_length:
            return [message]
            
        chunks = []
        while len(message) > 0:
            if len(message) <= max_length:
                chunks.append(message)
                break

            # Find the last newline within the limit to break cleanly
            split_index = message.rfind('\n', 0, max_length)
            if split_index == -1:
                # If no newline is found, just hard split
                split_index = max_length
                
            chunks.append(message[:split_index])
            message = message[split_index:].lstrip()

        return chunks

    def broadcast(self, message: str) -> bool:
        """Sends the message to the configured channel with character escaping for stability."""
        if not self.bot_token or not self.chat_id:
            print("Telegram credentials are missing. Skipping broadcast.")
            return False

        # Helper to escape characters that break Telegram's Markdown V1
        # We escape everything that isn't our intended *bold* markers
        def escape_markdown(text):
            # We want to keep *Title* intact, but escape _ and * elsewhere.
            # This is a bit tricky, so we'll do a safe escape of _ which is the main culprit in links.
            return text.replace("_", "\\_")

        safe_message = escape_markdown(message)
        chunks = self.split_message(safe_message)
        success = True

        for chunk in chunks:
            payload = {
                "chat_id": self.chat_id,
                "text": chunk,
                "parse_mode": "Markdown",
                "disable_web_page_preview": True
            }
            
            try:
                response = requests.post(self.api_url, json=payload)
                response.raise_for_status()
                print(f"Message chunk successfully sent to {self.chat_id}")
            except requests.exceptions.RequestException as e:
                print(f"Failed to send message to Telegram: {e}")
                if hasattr(e, 'response') and e.response is not None:
                    print(f"Response: {e.response.text}")
                success = False

        return success
