# Net Reseter

A simple network watchdog script that monitors connectivity and automatically reboots the machine when ping failures exceed a threshold.

## How it works

1. Pings `8.8.8.8` every 2 seconds
2. If ping fails 10 times consecutively, it reboots the system
3. Repeats indefinitely

## Requirements

- Linux with `ping` command
- Python 3
- Root privileges (for `reboot` command)

## Usage

```bash
sudo python3 main.py
```

### Auto-start on boot (crontab)

```bash
sudo crontab -e
```

Add:

```
@reboot /usr/bin/python3 /path/to/root-project/main.py > 2>&1
```

## Configuration

Edit `main.py` to change these values:

| Variable      | Default   | Description                        |
| ------------- | --------- | ---------------------------------- |
| `PING_TARGET` | `8.8.8.8` | Address to ping                    |
| `MAX_TIMEOUT` | `10`      | Consecutive failures before reboot |
