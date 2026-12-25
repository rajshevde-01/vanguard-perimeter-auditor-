import pytest
from unittest.mock import patch, MagicMock
from src.core import ApplianceAuditor

def test_zyxel_audit_positive():
    config = {'timeout': 1}
    auditor = ApplianceAuditor(config)
    
    with patch('requests.get') as mock_get:
        mock_get.return_value.status_code = 200
        result = auditor.audit_zyxel_creds("1.1.1.1")
        assert result['status'] == "POTENTIAL"
        assert "CVE-2020-29583" in result['vulnerability']

def test_manageengine_audit_negative():
    config = {'timeout': 1}
    auditor = ApplianceAuditor(config)
    
    with patch('requests.get') as mock_get:
        mock_get.return_value.status_code = 404
        result = auditor.audit_manageengine_upload("1.1.1.1")
        assert result['status'] == "SAFE"