from telegram import Bot
import time
import random
import os
import requests

# Bot Token এবং Chat ID
bot_token = input("Bot Token লিখো: ")
chat_id = input("Chat ID লিখো: ")
bot = Bot(token=bot_token)

# Predefined auto collect messages (উদাহরণ)
predefined_messages = [
    "হাই! কেমন আছো?",
    "আজকের দিনটা কেমন যাচ্ছে?",
    "মজা করছে তো?",
    "কোথায় আছো আজ?",
    "সব ঠিক আছে তো?",
    "বাড়ীওয়ালাড় ছোট ছেলের , 
    
    "জদি ভাল কমেন্টস",
   "যাই হোক মুল কথাতে আশা যাক। ",
  
   
]
# নিজের মেসেজ ফাইল
user_messages_file = input(" (murgi.txt): ")

# ওয়েব থেকে random messages collect করার উদাহরণ (লিগ্যাল ওয়েবপেজ)
try:
    url = " "  # উদাহরণ URL
    response = requests.get(url)
    if response.status_code == 200:
        web_messages = response.text.splitlines()
    else:
        web_messages = []
except:
    web_messages = []

# ইউজারের মেসেজ লোড করা
try:
    with open(user_messages_file, "r", encoding="utf-8") as f:
        user_messages = f.read().splitlines()
except FileNotFoundError:
    print("ফাইল পাওয়া যায়নি।")
    user_messages = []

# সব মেসেজ একত্র করা
all_messages = user_messages + predefined_messages + web_messages

# কতগুলো মেসেজ পাঠাতে চাও
count = int(input("1000 "))

# লগ ফাইল তৈরি
success_log = "success_log.txt"
fail_log = "fail_log.txt"

# মেসেজ পাঠানো
for i in range(count):
    msg = random.choice(all_messages)  # Random মেসেজ
    try:
        bot.send_message(chat_id=chat_id, text=msg)
        print(f"পাঠানো হয়েছে: {msg}")
        with open(success_log, "a", encoding="utf-8") as log:
            log.write(f"{msg}\n")
        time.sleep(1)
    except Exception as e:
        print(f"সমস্যা হয়েছে: {e}")
        with open(fail_log, "a", encoding="utf-8") as log:
            log.write(f"{msg} | Error: {e}\n")

print("complete ")
