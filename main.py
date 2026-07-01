import subprocess
import time
import argparse

args = argparse.ArgumentParser()
args.add_argument('interface', nargs='?', default='wlan1', help='interface name')
args = args.parse_args()
INTERFACE = args.interface

def run_command(cmd: str):
    try:
        return subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=10)
    except Exception as e:
        print(f"Error running command '{cmd}': {e}")
        return None

def down():
    print(f"Bringing down {INTERFACE}...")
    result = run_command(f"ip link set {INTERFACE} down")
    if result is None or result.returncode != 0:
        print(f"Failed to bring down {INTERFACE}")

def up():
    print(f"Bringing up {INTERFACE}...")
    result = run_command(f"ip link set {INTERFACE} up")
    if result is None or result.returncode != 0:
        print(f"Failed to bring up {INTERFACE}")

def check_ping(address: str):
    try:
        result = run_command(f"ping -c 1 -W 5 {address}")
        return result is not None and result.returncode == 0
    except Exception as e:
        print(f"Ping error: {e}")
        return False


def main():
    timeout_count = 0
    PING_TARGET = "8.8.8.8"
    MAX_TIMEOUT = 10
    COOLDOWN = 300 

    while True:
        try:
            if not check_ping(PING_TARGET):
                timeout_count += 1
                print(f"Ping failed ({timeout_count}/{MAX_TIMEOUT})")
            else:
                timeout_count = 0
                print("Ping ok")

            if timeout_count >= MAX_TIMEOUT:
                print("Restarting interface...")
                down()
                time.sleep(3)
                up()
                timeout_count = 0
                print(f"Waiting {COOLDOWN//60} minutes...")
                time.sleep(COOLDOWN)

            time.sleep(1)
        except KeyboardInterrupt:
            print("\nStopped by user.")
            break
        except Exception as e:
            print(f"Unexpected error: {e}")
            time.sleep(5)


if __name__ == "__main__":
    main()