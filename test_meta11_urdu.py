import requests
import json
import time

def test():
    print("--- 🗣️ Urdu Voice Chat API Verification ---")
    url = "http://localhost:4000/api/chat"
    
    queries = [
        "مارکیٹ کا حال کیا ہے؟", # Market Status
        "آپ کی کیفیت کیسی ہے؟", # Mood/Feel
        "میرا منافع کتنا ہے؟", # Profit
        "سلام" # Hello
    ]
    
    for q in queries:
        print(f"\nUser: {q}")
        try:
            resp = requests.post(url, json={"message": q})
            if resp.status_code == 200:
                data = resp.json()
                print(f"AI: {data.get('reply')}")
            else:
                print(f"❌ Error: {resp.status_code}")
        except Exception as e:
            print(f"❌ Connection Error: {e}")
            print("Ensure backend is running on port 4000.")
            return

    print("\n✅ Urdu Chat Verification Complete.")

if __name__ == "__main__":
    test()
