import argparse
import yaml
import sys
from core import ApplianceAuditor
from reporter import AuditReporter

def main():
    parser = argparse.ArgumentParser(description="Vanguard Perimeter Auditor CLI")
    parser.add_argument("--target", help="Single target IP/Hostname")
    parser.add_argument("--config", help="Path to YAML config file")
    parser.add_argument("--module", choices=['zyxel', 'manageengine', 'all'], default='all')
    args = parser.parse_args()

    config = {}
    if args.config:
        with open(args.config, 'r') as f:
            config = yaml.safe_load(f)
    
    targets = [args.target] if args.target else config.get('targets', [])
    if not targets:
        print("Error: No targets specified.")
        sys.exit(1)

    auditor = ApplianceAuditor(config)
    reporter = AuditReporter()
    all_results = []

    for target in targets:
        if args.module in ['zyxel', 'all']:
            res = auditor.audit_zyxel_creds(target)
            res['target'] = target
            all_results.append(res)
        
        if args.module in ['manageengine', 'all']:
            res = auditor.audit_manageengine_upload(target)
            res['target'] = target
            all_results.append(res)

    reporter.print_table(all_results)

if __name__ == "__main__":
    main()