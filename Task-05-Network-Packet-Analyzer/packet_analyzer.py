
from scapy.all import sniff, IP, TCP, UDP, ICMP

def analyze_packet(packet):

    if IP in packet:
        ip_layer = packet[IP]

        source_ip = ip_layer.src
        destination_ip = ip_layer.dst

        if TCP in packet:
            protocol = "TCP"
            source_port = packet[TCP].sport
            destination_port = packet[TCP].dport

        elif UDP in packet:
            protocol = "UDP"
            source_port = packet[UDP].sport
            destination_port = packet[UDP].dport

        elif ICMP in packet:
            protocol = "ICMP"
            source_port = "-"
            destination_port = "-"

        else:
            protocol = "Other"
            source_port = "-"
            destination_port = "-"

        payload_size = len(bytes(ip_layer.payload))

        print("\n========== PACKET DETAILS ==========")
        print("Source IP       :", source_ip)
        print("Destination IP  :", destination_ip)
        print("Protocol        :", protocol)
        print("Source Port     :", source_port)
        print("Destination Port:", destination_port)
        print("Payload Size    :", payload_size, "bytes")
        print("====================================")


print("===== NETWORK PACKET ANALYZER =====")
print("Capturing up to 20 IP packets...")
print("Press Ctrl+C to stop.")

try:
    sniff(
        filter="ip",
        prn=analyze_packet,
        count=20,
        store=False
    )

    print("\nPacket capture completed.")

except KeyboardInterrupt:
    print("\nPacket capture stopped by user.")

except Exception as error:
    print("\nError:", error)
    print("Check Npcap installation and administrator permissions.")
