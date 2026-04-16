from config import Config
from agents.gmail import GmailConnector
from agents.ai import AIProcessor
from agents.telegram import TelegramBroadcaster

def main():
    # 1. Validate configuration
    Config.validate()
    print("--- Starting Newsletter Broadcaster Pipeline ---")

    # 2. Initialize Agents
    print("Initializing agents...")
    gmail_agent = GmailConnector()
    ai_agent = AIProcessor(model_name=Config.GEMINI_MODEL_NAME)
    telegram_agent = TelegramBroadcaster(
        bot_token=Config.TELEGRAM_BOT_TOKEN, 
        chat_id=Config.TELEGRAM_CHANNEL_ID
    )

    # 3. Fetch Emails
    print("Fetching latest newsletters...")
    epochs = gmail_agent.fetch_latest_newsletters()
    if not epochs:
        print("No newsletters found.")
        return

    print(f"Found {len(epochs)} newsletters to process.")

    # 4. Process and Broadcast each
    for email_data in epochs:
        print(f"\nProcessing email ID: {email_data['id']}")
        print(f"Snippet: {email_data['snippet']}")
        
        # Transform the content using AI
        print("Extracting and summarizing content via AI...")
        try:
            summary = ai_agent.process_content(email_data["content"])
            print("Content processed successfully.")
            print(summary)
        except Exception as e:
            print(f"Failed to process content with AI: {e}")
            continue

        # Broadcast to Telegram
        print("Broadcasting to Telegram...")
        telegram_agent.broadcast(summary)
        
    print("\n--- Pipeline Completed ---")

if __name__ == "__main__":
    main()
