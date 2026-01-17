
# process info 
class Process:
    def __init__(self, data):
        self.pid = data["pid"]
        self.ppid = data["ppid"]
        self.name = data["name"]
        self.cpu = data["cpu"]
        self.rss_kb = data["rss_kb"]
        self.state = data["state"]

