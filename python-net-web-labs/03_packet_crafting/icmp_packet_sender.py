from scapy.all import IP, ICMP, sr1


def send_packet(target_ip: str = "8.8.8.8", timeout: int = 3) -> None:
    packet = IP(dst=target_ip) / ICMP()
    print(f"[*] Sending ICMP packet to {target_ip}...")
    response = sr1(packet, timeout=timeout, verbose=False)

    if response:
        print(f"[+] Response received from {response.src}:\n")
        response.show()
    else:
        print("!!! No response received !!!")


if __name__ == "__main__":
    send_packet()
