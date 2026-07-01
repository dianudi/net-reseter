# Net Reseter

A simple network interface watchdog script that monitors connectivity and automatically resets the network interface when ping failures exceed a threshold.

## How it works

1. Pings `8.8.8.8` every second
2. If ping fails 10 times consecutively, it brings the interface down and back up
3. After restart, waits 5 minutes for the connection to stabilize
4. Repeats indefinitely

## Requirements

- Linux with `ip` and `ping` commands
- Python 3
- Root privileges (for `ip link` commands)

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

| Variable      | Default   | Description                       |
| ------------- | --------- | --------------------------------- |
| `INTERFACE`   | `wlan1`   | Network interface to reset        |
| `PING_TARGET` | `8.8.8.8` | Address to ping                   |
| `MAX_TIMEOUT` | `10`      | Consecutive failures before reset |
| `COOLDOWN`    | `300`     | Wait time after reset (seconds)   |
