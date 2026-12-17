import random, time, json
from fbchat import Client
from fbchat.models import Message

# 👇 এইখানে তোমার কুকি বসাও 👇
COOKIES_JSON = """datr=mz3XarbgNpTIuJMbXMFYKg2m; sb=mz3Xam9_-ZRMLubBGT0coplQ; ps_l=1; ps_n=1; x-referer=eyJyIjoiL2hvbWUucGhwIiwiaCI6Ii9ob21lLnBocCIsInMiOiJtIn0%3D; pas=61595285113248%3AGuhIPmKCIF%2C61561332670031%3AX8JtlxOtZr; vpd=v1%3B778x411x1.75; m_pixel_ratio=1.75; c_user=61561332670031; xs=8%3AaFQ5FkGGZBlNXg%3A2%3A1794497578%3A-1%3A-1; locale=bn_IN; fr=0lLFV145QFHCAi0Yp.AWc1_nP1dOsTZe1eu6udiYzCYrWKhDTW2oGyTLgTjBXzD0YC8tQ.Bq1z2b..AAA.0.0.BrI2dK.AWcLwn0LgmK4IfLdO8BWygkC618; wl_cbv=v2%3Bclient_version%3A3396%3Btimestamp%3A1797482314; fbl_st=101220177%3BT%3A29958038"""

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
