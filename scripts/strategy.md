
# Technical Strategy

## Performance Monitoring
- Use Linux tools: `top`, `vmstat`, `iostat`, `sar`, `df`
- Automate monitoring via `scripts/monitor_vm.sh`
- Store metrics in `results/vm_monitor.log`
- Trigger alerts when CPU > 80% or memory > 90%
- Benchmark load using `stress-ng`

## Snapshot Automation
- Implemented using Python + pyVmomi (`scripts/snapshot_manager.py`)
- Functions:
  - Create snapshot with timestamp
  - Retain only latest 7 snapshots
  - Rollback to latest snapshot
- Unit tests with `unittest.mock` to simulate vCenter behavior
- PowerCLI equivalent:  
  ```powershell
  New-Snapshot -VM "my-linux-vm" -Name "Auto-Snapshot" -Description "Automated snapshot"
