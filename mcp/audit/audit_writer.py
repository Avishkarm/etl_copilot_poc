import json
import datetime


class AuditWriter:
    def write(self, envelope, plan):
        record = {
            "timestamp": datetime.datetime.utcnow().isoformat(),
            "prompt": envelope.prompt,
            "platform": envelope.platform,
            "plan": plan.dict(),
        }
        with open("audit.log", "a") as f:
            f.write(json.dumps(record) + "\n")
