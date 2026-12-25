import requests
import logging
from typing import Dict, List

class ApplianceAuditor:
    def __init__(self, config: Dict):
        self.config = config
        self.timeout = config.get('timeout', 5)
        self.headers = {'User-Agent': config.get('user_agent', 'VPA/1.0')}

    def audit_zyxel_creds(self, target: str) -> Dict:
        """Check for CVE-2020-29583: Zyxel Hard-coded 'zyfse' account."""
        url = f"https://{target}/ztp/cgi-bin/handler"
        # This is a representative check for the existence of the management interface
        # and potential credential submission.
        try:
            response = requests.get(url, headers=self.headers, timeout=self.timeout, verify=False)
            if response.status_code == 200:
                return {"vulnerability": "CVE-2020-29583", "status": "POTENTIAL", "detail": "Zyxel ZTP interface detected"}
        except Exception as e:
            return {"error": str(e)}
        return {"status": "SAFE"}

    def audit_manageengine_upload(self, target: str) -> Dict:
        """Check for CVE-2019-8394 / CVE-2020-10189: Zoho ManageEngine File Upload."""
        endpoints = [
            "/isapi/upload",
            "/servlet/UpLoadServlet",
            "/MDM_FileUpload"
        ]
        findings = []
        for ep in endpoints:
            try:
                url = f"http://{target}{ep}"
                res = requests.get(url, headers=self.headers, timeout=self.timeout)
                if res.status_code in [200, 405]: # 405 Method Not Allowed suggests endpoint exists
                    findings.append(ep)
            except:
                continue
        
        if findings:
            return {"vulnerability": "ManageEngine-Upload-Flaw", "status": "VULNERABLE", "detail": f"Endpoints found: {findings}"}
        return {"status": "SAFE"}