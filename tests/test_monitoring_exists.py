import os
def test_monitoring_script_exists():
    assert os.path.exists("scripts/monitor_vm.sh"), "monitor_vm.sh not found"
