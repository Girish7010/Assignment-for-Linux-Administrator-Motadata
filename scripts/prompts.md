
# AI Prompts

## Prompt 1: Diagnosing High CPU/Memory/Disk Usage
*"I have a Linux VM running inside VMware vSphere/ESXi that is reporting high CPU (90%+), memory pressure, and disk latency. Generate a detailed diagnostic workflow combining Linux OS-level tools (`top`, `vmstat`, `iostat`, `sar`, `df`) and VMware vSphere commands (`esxtop`, vCenter metrics`). Provide a Bash or Python script that periodically collects CPU, memory, and disk utilization from the VM, writes them to a log file, and triggers an alert if thresholds are exceeded (e.g., CPU > 80%, Memory > 90%, Disk > 85%). Include guidance on how to differentiate whether the bottleneck is inside the guest OS, caused by the application, or due to the vSphere host resource contention (CPU Ready, Co-Stop, Datastore latency)."*

**Intent:**  
To quickly isolate performance bottlenecks in a Linux VM running on VMware — whether they originate from inside the guest OS (apps) or the underlying vSphere host (resource contention).

**How AI Helps:**  
- Provides a structured troubleshooting workflow.  
- Suggests automation scripts.  
- Bridges OS and VMware visibility.

---

## Prompt 2: Automating VM Snapshot Creation & Rollback
*"Write a Python script using `pyVmomi` (VMware vSphere SDK for Python) that connects to vCenter, authenticates securely, and automates snapshot management for Linux VMs. The script should:  
1. Create a snapshot with a timestamp-based name.  
2. Retain only the latest 7 snapshots (delete older ones).  
3. Provide a rollback function to revert a VM to the latest snapshot in case of failure.  
4. Include proper error handling, logging, and security best practices.  
Also, provide an equivalent PowerCLI one-liner that a sysadmin could run if they prefer PowerShell."*

**Intent:**  
To reduce manual snapshot creation/deletion and ensure a simple, automated rollback plan for recovery.

**How AI Helps:**  
- Generates ready-to-use automation scripts.  
- Enforces retention logic.  
- Improves recovery speed.
EOF
