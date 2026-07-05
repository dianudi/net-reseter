import subprocess
import time

def run_command(cmd: str):
    try:
        return subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=10)
    except Exception as e:
        print(f"Error running command '{cmd}': {e}")
        return None

def system_reboot():
    try:
        run_command("reboot")
    except Exception as e:
        print(f"Error rebooting: {e}")

def check_ping(address: str):
    try:
        result = run_command(f"ping -c 1 -W 5 {address}")
        return result is not None and result.returncode == 0
    except Exception as e:
        print(f"Ping error: {e}")
        return False


def main():
    timeout_count = 0
    PING_TARGET = "10.8.8.8"
    MAX_TIMEOUT = 10

    while True:
        try:
            if not check_ping(PING_TARGET):
                timeout_count += 1
                print(f"Ping failed ({timeout_count}/{MAX_TIMEOUT})")
            else:
                timeout_count = 0
                print("Ping ok")

            if timeout_count >= MAX_TIMEOUT:
                print("Rebooting...")
                system_reboot()

            time.sleep(2)
        except KeyboardInterrupt:
            print("\nStopped by user.")
            break
        except Exception as e:
            print(f"Unexpected error: {e}")
            time.sleep(5)


if __name__ == "__main__":
    main()