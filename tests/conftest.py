import pytest


@pytest.fixture
def mock_os_actions(mocker):
    """Replaces real browser and app launches with safe mocks."""
    mock_browser = mocker.patch("action.webbrowser.open")
    mock_popen = mocker.patch("action.subprocess.Popen")
    return {
        "browser": mock_browser,
        "popen": mock_popen,
    }