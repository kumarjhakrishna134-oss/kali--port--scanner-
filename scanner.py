import socket

# Jis IP ko scan karna hai
target = input("Enter Target IP: ")

# Kitne port tak scan karna hai
start_port = int(input("Enter Start Port: "))
end_port = int(input("Enter End Port: "))

print(f"\nScanning {target} from port {start_port} to {end_port}\n")

# Har port ko check karo
for port in range(start_port, end_port + 1):
    # Socket banao
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.3) # 0.5 sec me reply na aaye to skip
    
    # Connect karne ki koshish
    result = s.connect_ex((target, port))
    
    if result == 0:
        print(f"Port {port}: OPEN")
    
    s.close()

print("\nScan Complete!")
