import pytest
from action import open_app, open_website


@pytest.mark.parametrize("site, expected_url", [
    ("google", "https://www.google.com"),
    ("youtube", "https://www.youtube.com"),
    ("github", "https://github.com"),
])
def test_open_website_valid(mock_os_actions, site, expected_url):
    result = open_website(site)

    assert result == f"Opening {site}"
    mock_os_actions["browser"].assert_called_once_with(expected_url)


def test_open_website_unknown(mock_os_actions, capsys):
    result = open_website("unknownsite")
    captured = capsys.readouterr()

    assert result is None
    assert "Website not found." in captured.out
    mock_os_actions["browser"].assert_not_called()


@pytest.mark.parametrize("app_name, expected_exe", [
    ("calculator", "calc.exe"),
    ("notepad", "notepad.exe"),
])
def test_open_app_valid(mock_os_actions, app_name, expected_exe):
    result = open_app(app_name)

    assert result == f"Opening {app_name}"
    mock_os_actions["popen"].assert_called_once_with(expected_exe)


def test_open_app_unknown(mock_os_actions):
    result = open_app("spotify")

    assert result == "App not found"
    mock_os_actions["popen"].assert_not_called()