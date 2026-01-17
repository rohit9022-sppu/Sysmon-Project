.PHONY: all backend frontend run clean

BACKEND_DIR = backend
FRONTEND_DIR = frontend

all: backend

backend:
	@echo "Building backend..."
	$(MAKE) -C $(BACKEND_DIR)

frontend:
	@echo "Frontend is Python-based (no build step)"

run: backend
	@echo "Starting SysMon..."
	@echo "Backend will run in background"
	@cd $(BACKEND_DIR) && ./sysmon_backend &
	@sleep 1
	@cd $(FRONTEND_DIR) && python3 main.py

clean:
	@echo "Cleaning backend..."
	$(MAKE) -C $(BACKEND_DIR) clean
	@rm -f /tmp/sysmon.sock

