# Scapy library se sniff aur IP module import kar rahe hain
from scapy.all import sniff, IP

# Jab bhi koi packet aaye, yeh function chalega
def show_packet_info(packet):
    # Agar packet mein IP layer hai to aage kaam karo
    if IP in packet:
        # Source IP nikaal rahe hain
        source_ip = packet[IP].src
        
        # Destination IP nikaal rahe hain
        destination_ip = packet[IP].dst
        
        # Protocol number nikaal rahe hain (TCP = 6, UDP = 17, etc.)
        protocol = packet[IP].proto

        # Sab info ko print kar rahe hain, easy language mein
        print("\n New Packet Captured:")
        print(f"From: {source_ip}")
        print(f" To:   {destination_ip}")
        print(f" Protocol Used: {protocol}")
        print(f" Packet Summary: {packet.summary()}")

# Terminal mein batayenge ke sniffing start ho gayi hai
print(" Starting Packet Sniffing... (Press CTRL+C to stop)\n")

# Yeh 10 packets capture karega aur har ek ke liye upar wala function call karega
sniff(prn=show_packet_info, count=20)
