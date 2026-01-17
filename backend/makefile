CC = gcc
CFLAGS = -Wall -Wextra -Wno-unused-result -Wno-implicit-function-declaration -O2

SRC = src/main.c src/socket.c src/proc.c src/json.c
OUT = sysmon_backend

all:
	$(CC) $(CFLAGS) $(SRC) -o $(OUT)

clean:
	rm -f $(OUT)
	rm -f /tmp/sysmon.sock

