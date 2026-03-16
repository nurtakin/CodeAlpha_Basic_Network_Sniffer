from scapy.all import * 

def packet_callback(packet):
    if packet.haslayer(IP):
        print("Source IP:", packet[IP].src)
        print("Destination IP:", packet[IP].dst)
        print("Protocol:", packet[IP].proto)
        if packet.haslayer(Raw):
            print("Payload:", packet[Raw].load)
        print("---------------------------")

sniff(iface="eth0", filter="tcp", prn=packet_callback, count=20)



