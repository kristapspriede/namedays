import json
import os
from datetime import datetime
import requests
from dotenv import load_dotenv

def get_todays_namedays():
    """Reads the JSON dictionary and finds the names for today's date."""
    try:
        with open('namedays.json', 'r', encoding='utf-8') as f:
            # json.load will now create a single dictionary
            all_namedays = json.load(f)
    except FileNotFoundError:
        print("Error: namedays.json not found.")
        return None

    # Get today's date in MM-DD format
    today_str = datetime.now().strftime('%m-%d')
    
    # NEW: Directly look up the date as a key in the dictionary.
    # The .get() method is safer than [] because it returns None if the key is not found.
    return all_namedays.get(today_str)


def send_telegram_message(message):
    """Sends a message to the specified Telegram chat."""
    load_dotenv()
    bot_token = os.getenv('BOT_TOKEN')
    chat_id = os.getenv('CHAT_ID')

    if not bot_token or not chat_id:
        print("Error: BOT_TOKEN or CHAT_ID is not set in the .env file.")
        return

    url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
    payload = {'chat_id': chat_id, 'text': message, 'parse_mode': 'Markdown'}
    
    try:
        response = requests.post(url, json=payload)
        if response.status_code == 200:
            print("Message sent successfully!")
        else:
            print(f"Failed to send message: {response.status_code} - {response.text}")
    except requests.exceptions.RequestException as e:
        print(f"An error occurred: {e}")


if __name__ == "__main__":
    print(f"Checking for name days on {datetime.now().strftime('%Y-%m-%d')}")
    names = get_todays_namedays()
    
    if names:
        names_str = " un ".join(names)
        date_str = datetime.now().strftime('%d.%m.%Y')
        message = f"Labrīt! ☀️\nŠodien, {date_str}, vārda dienu svin: *{names_str}*!\n\nApsveicam! 🎉"
        send_telegram_message(message)
    else:
        message = "Šodien vārda dienu nav."
        send_telegram_message(message)