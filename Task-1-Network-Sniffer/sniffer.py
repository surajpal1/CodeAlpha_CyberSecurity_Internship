
from scapy.all import sniff, IP, TCP, UDP, ICMP
from datetime import datetime

packet_count = 0

def show_packet(packet):
    global packet_count

    if IP in packet:
        packet_count += 1

        ip_layer = packet[IP]

        if TCP in packet:
            protocol = "TCP"
            src_port = packet[TCP].sport
            dst_port = packet[TCP].dport

        elif UDP in packet:
            protocol = "UDP"
            src_port = packet[UDP].sport
            dst_port = packet[UDP].dport

        elif ICMP in packet:
            protocol = "ICMP"
            src_port = "-"
            dst_port = "-"

        else:
            protocol = "Other"
            src_port = "-"
            dst_port = "-"

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        log = (
            f"[{timestamp}] Packet #{packet_count} | "
            f"Source: {ip_layer.src} | "
            f"Destination: {ip_layer.dst} | "
            f"Protocol: {protocol} | "
            f"Source Port: {src_port} | "
            f"Destination Port: {dst_port}"
        )

        print(log)

        with open("network_log.txt", "a", encoding="utf-8") as file:
            file.write(log + "\n")


print("================================")
print("       NETWORK SNIFFER")
print("================================")
print("Capturing network packets...")
print("Press CTRL+C to stop.\n")

try:
    sniff(prn=show_packet, store=False)

except KeyboardInterrupt:
    print("\nSniffer stopped.")
    print("Total packets captured:", packet_count)
    print("Log saved in network_log.txt")
