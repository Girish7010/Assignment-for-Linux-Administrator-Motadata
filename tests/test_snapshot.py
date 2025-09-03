from unittest.mock import MagicMock

def test_snapshot_creation_mock():
    vm = MagicMock()
    vm.CreateSnapshot_Task.return_value = "mock-task"
    result = vm.CreateSnapshot_Task(
        name="Test-Snap", description="Mock snapshot", memory=False, quiesce=True
    )
    assert result == "mock-task"
    vm.CreateSnapshot_Task.assert_called_once()
