import socket
import threading
import time

target = input("Enter Target IP or Hostname: ")

start_port = int(input("Enter Start Port: "))
end_port = int(input("Enter End Port: "))

print(f"\nScanning {target}...\n")

start_time = time.time()

file = open("results.txt", "w")

file.write(f"Port Scan Results for {target}\n")
file.write("=" * 40 + "\n")

lock = threading.Lock()


def scan_port(port):
    try:
        scanner = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        scanner.settimeout(1)

        result = scanner.connect_ex((target, port))

        if result == 0:
            try:
                service = socket.getservbyport(port)
            except:
                service = "Unknown"

            output = f"[OPEN] Port {port} - {service}"

            with lock:
                print(output)
                file.write(output + "\n")

        scanner.close()

    except Exception as e:
        print(f"Error scanning port {port}: {e}")


# Create and start threads
threads = []

for port in range(start_port, end_port + 1):
    thread = threading.Thread(target=scan_port, args=(port,))
    threads.append(thread)
    thread.start()

# Wait for all threads to finish
for thread in threads:
    thread.join()

end_time = time.time()

print("\nScan Complete!")
print(f"Time Taken: {round(end_time - start_time, 2)} seconds")

file.write("\nScan Complete!\n")
file.write(f"Time Taken: {round(end_time - start_time, 2)} seconds\n")

file.close()