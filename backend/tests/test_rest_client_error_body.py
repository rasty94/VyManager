from unittest.mock import patch

import pytest
import requests

from pyvyos.core.rest_client import RestClient


def _http_error_response(body: bytes) -> requests.Response:
    resp = requests.Response()
    resp.status_code = 500
    resp._content = body
    return resp


def test_non_json_error_body_is_reported():
    status, _, error = RestClient._validate_response(_http_error_response(b"<html>boom</html>"))
    assert status == 500
    assert error == "HTTP Error 500: <html>boom</html>"


def test_keyboard_interrupt_while_parsing_error_body_propagates():
    resp = _http_error_response(b"{}")
    with patch.object(requests.Response, "json", side_effect=KeyboardInterrupt):
        with pytest.raises(KeyboardInterrupt):
            RestClient._validate_response(resp)
