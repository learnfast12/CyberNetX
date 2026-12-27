class GuardianAlert:
    def send_alert(self, message=None, **details):
        print(f"Alert (not sent, demo only): {message or details}")
        return False
