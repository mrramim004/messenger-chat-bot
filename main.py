import random, time, json
from fbchat import Client
from fbchat.models import Message

# 👇 এইখানে তোমার কুকি বসাও 👇
COOKIES_JSON = """এইখানে তোমার কুকি বসাও"""

cookies = json.loads(COOKIES_JSON)
session_cookies = {}
for c in cookies:
    if isinstance(c, dict):
        session_cookies[c.get("name")] = c.get("value")

class Sokhina(Client):
    def onMessage(self, mid, author_id, message_object, thread_id, thread_type, **kwargs):
        if author_id == self.uid:
            return
        text = message_object.text.lower() if message_object.text else ""
        if "সখিনা" in text or "sokhina" in text:
            replies = ["জি কও, আমি সখিনা! 🌚 কি হইছে?", "হুম কও, শুনতেছি 🥺", "আরে কও না, আমি তো আছিই!"]
            reply = random.choice(replies)
            time.sleep(2)
            self.send(Message(text=reply), thread_id=thread_id, thread_type=thread_type)
            print(f"উত্তর দিছি: {reply}")

print("Sokhina চালু হইতেছে...")
client = Sokhina("", "", session_cookies=session_cookies)
client.listen()
