## Motadata VM Monitoring & Snapshot Utilities

A small toolkit for basic Linux VM monitoring (CPU, memory, disk) and VMware vCenter snapshot automation.

### Project structure

```
Motadata/
  Motadata/
    scripts/
      monitor_vm.sh          # Collects basic system metrics and appends to results/vm_monitor.log
      snapshot_manager.py    # Template for taking a VM snapshot via pyVmomi
    tests/
      test_monitoring_exists.py
      test_snapshot.py
    results/
      vm_monitor.log         # Created at runtime by monitor_vm.sh
    pytest.ini
```

### Prerequisites

- Bash (for `monitor_vm.sh`)
- Standard Linux tools used by the monitor script: `top`, `awk`, `free`, `df`
- Python 3.9+ (only if using `snapshot_manager.py`)
- Optional: `pyVmomi` package for VMware vCenter API access

Install `pyVmomi` if you plan to use the snapshot manager:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install pyvmomi
```

### Usage

#### 1) Monitor VM metrics (CPU, memory, disk)

The script appends a timestamped one-line summary to `Motadata/results/vm_monitor.log` and prints a simple alert if CPU usage exceeds 80%.

```bash
cd Motadata
bash Motadata/scripts/monitor_vm.sh
```

Example output line in the log:

```
2025-01-01 12:34:56 CPU=17.3% MEM=42.15% DISK=61%
```

To run periodically via cron (every 5 minutes):

```bash
crontab -e
# Add a line like the following (adjust the absolute path to your environment)
*/5 * * * * cd /home/neo/Desktop/Motadata && bash Motadata/scripts/monitor_vm.sh >> /dev/null 2>&1
```

#### 2) Create a snapshot on vCenter (template)

`snapshot_manager.py` is a minimal example using `pyVmomi`. It expects the following environment variables:

- `VCENTER`: vCenter server hostname or IP (default: `vcenter.example.com`)
- `VC_USER`: vCenter username (default: `admin`)
- `VC_PASS`: vCenter password (default: `password`)
- `VM_NAME`: Target VM DNS name (default: `my-linux-vm`)

Run it like this:

```bash
cd Motadata
source .venv/bin/activate  # if you created a venv
export VCENTER="your-vcenter.example.com"
export VC_USER="administrator@vsphere.local"
export VC_PASS="your-password"
export VM_NAME="your-vm-dns-name"
python Motadata/scripts/snapshot_manager.py
```

Notes:
- The script uses an unverified SSL context for simplicity; adapt for production security requirements.
- If `pyVmomi` is not installed, the script prints a message and exits.

### Testing

Run the test suite from the repository root:

```bash
cd Motadata
pytest -q
```

Tests include:
- Presence of `Motadata/scripts/monitor_vm.sh`
- A basic mock-based snapshot task call

### Logs

- Monitoring logs are written to `Motadata/results/vm_monitor.log` by default. The directory is created automatically if missing.

### Troubleshooting

- If `monitor_vm.sh` fails, ensure `top`, `awk`, `free`, and `df` are available in your PATH.
- For `snapshot_manager.py`, verify network reachability to vCenter and that credentials and `VM_NAME` are correct.
