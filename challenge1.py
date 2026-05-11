import base64

# Data dari tantangan
ciphertext_b64 = "yRvuVex/1U/YeNJUwyLdcf5/w0r4FJZNpS6fT+E="
ciphertext = base64.b64decode(ciphertext_b64)

def repeating_xor(data, key):
    # Melakukan XOR tiap byte data dengan byte kunci secara berulang
    return bytes([data[i] ^ key[i % len(key)] for i in range(len(data))])

# List kata kunci yang mungkin dari deskripsi soal
potential_keys = [
    "William", "william", 
    "Odessa", "odessa", 
    "Frankfurt", "frankfurt",
    "Paradeus", "paradeus",
    "commander", "dolls"
]

print("Mencoba melakukan dekripsi dengan kunci dari deskripsi...")

for k in potential_keys:
    decrypted = repeating_xor(ciphertext, k.encode())
    try:
        result = decrypted.decode('utf-8')
        # Format flag yang kita cari adalah UPI{...}
        if "UPI{" in result:
            print(f"\n[!] KETEMU!")
            print(f"Kunci: {k}")
            print(f"Flag : {result}")
            break
    except:
        continue
