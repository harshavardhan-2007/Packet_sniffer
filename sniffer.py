from scapy.all import sniff
from scapy.layers.inet import IP
def packet_callback(packet):
    if packet.haslayer(IP):
        print(f"source : {packet[IP].src} --> Destination: {packet[IP].dst}")

    
print("Packet Sniffer Started press ctr+c to Stop! ")
sniff(prn=packet_callback,store=False)

