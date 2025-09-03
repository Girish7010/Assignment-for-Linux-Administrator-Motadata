"""
VM snapshot manager using pyVmomi.
"""
import os, ssl, atexit
from datetime import datetime
try:
    from pyVim.connect import SmartConnect, Disconnect
    from pyVmomi import vim
except ImportError:
    print("pyVmomi not installed. This script is a template.")

VCENTER  = os.getenv("VCENTER", "vcenter.example.com")
VC_USER  = os.getenv("VC_USER", "admin")
VC_PASS  = os.getenv("VC_PASS", "password")
VM_NAME  = os.getenv("VM_NAME", "my-linux-vm")

def main():
    ctx = ssl._create_unverified_context()
    si = SmartConnect(host=VCENTER, user=VC_USER, pwd=VC_PASS, sslContext=ctx)
    atexit.register(Disconnect, si)
    content = si.RetrieveContent()
    vm = content.searchIndex.FindByDnsName(dnsName=VM_NAME, vmSearch=True)
    if not vm:
        print(f"VM {VM_NAME} not found")
        return
    snap_name = f"AutoSnap-{datetime.now().strftime('%Y%m%d-%H%M%S')}"
    task = vm.CreateSnapshot_Task(name=snap_name, description="Automated snapshot", memory=False, quiesce=True)
    print(f"Snapshot {snap_name} created. Task={task}")

if __name__ == "__main__":
    main()
