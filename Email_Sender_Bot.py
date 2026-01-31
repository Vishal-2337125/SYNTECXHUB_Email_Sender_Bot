import smtplib
import logging
import sys
import time
from email.message import EmailMessage
from pathlib import Path

# --- CUSTOM IMPORTS ---
import Sender_detail as sender
import Receipents as data_logic

# --- LOGGING SETUP ---
# Forces UTF-8 encoding to prevent the "UnicodeEncodeError"
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("bot_history.log", encoding='utf-8'),
        logging.StreamHandler(sys.stdout)
    ]
)

def get_content():
    print("\n" + "="*40)
    print("         EMAIL MESSAGE SETUP")
    print("="*40)
    attach_in = input("Drag file here (or Enter to skip): ").strip().replace('"', '').replace("'", "")
    subject = input("Subject: ").strip() or "No Subject"
    print("\nType your message below.")
    print("To finish: Press  Ctrl+Z (Windows) or Ctrl+D (Mac) , then Enter")
    print("-" * 40)
    body = sys.stdin.read()
    return attach_in, subject, body

def send_with_retry(server, msg, person_name, max_retries=3):
    attempt = 0
    while attempt < max_retries:
        try:
            server.send_message(msg)
            return True, "Success"
        except Exception as e:
            attempt += 1
            logging.warning(f"RETRY {attempt}/{max_retries} for {person_name}...")
            if attempt < max_retries:
                time.sleep(5)
            else:
                return False, str(e)

def main():
    # 1. Load data
    targets = data_logic.get_target_list()
    if not targets:
        return

    # 2. Get message content
    file_path, subject, body = get_content()

    # 3. Confirmation
    print(f"\nTargeting: {len(targets)} recipients.")
    confirm = input("Ready to send? (y/n): ").lower()
    if confirm != 'y':
        print("Operation cancelled.")
        return

    success_count = 0
    failed_names = []

    try:
        logging.info("Connecting to Google Servers...")
        with smtplib.SMTP_SSL(sender.SMTP_SERVER, sender.SMTP_PORT) as server:
            server.login(sender.EMAIL, sender.PASSWORD)
            
            for index, person in enumerate(targets):
                current_num = index + 1
                total = len(targets)
                
                msg = EmailMessage()
                msg['Subject'] = subject
                msg['From'] = sender.EMAIL
                msg['To'] = person['email']
                msg.set_content(body.replace("[name]", person['name']))

                if file_path and Path(file_path).exists():
                    p = Path(file_path)
                    with open(p, 'rb') as f:
                        msg.add_attachment(f.read(), maintype='application', 
                                           subtype='octet-stream', filename=p.name)
                
                # Send logic
                is_sent, error_msg = send_with_retry(server, msg, person['name'])
                
                if is_sent:
                    logging.info(f"SENT [{current_num}/{total}] to {person['name']}")
                    success_count += 1
                else:
                    logging.error(f"FAILED [{current_num}/{total}] to {person['name']}")
                    failed_names.append(f"{person['name']} (Reason: {error_msg})")
                
                # Delay for safety
                if index < len(targets) - 1:
                    time.sleep(2)

        # --- FINAL TERMINAL SUMMARY ---
        print("\n" + "="*40)
        print("         FINAL STATUS REPORT")
        print("="*40)
        print(f"Total Attempted: {len(targets)}")
        print(f"Successfully Sent: {success_count}")
        print(f"Total Failed: {len(failed_names)}")
        
        if failed_names:
            print("\nList of Failures:")
            for f in failed_names:
                print(f"- {f}")
        print("="*40)

    except Exception as e:
        logging.critical(f"CRITICAL ERROR: {e}")

if __name__ == "__main__":
    main()
