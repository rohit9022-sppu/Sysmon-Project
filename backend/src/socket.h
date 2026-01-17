#ifndef SOCKET_H
#define SOCKET_H

#define SOCKET_PATH "/tmp/sysmon.sock"

int create_server_socket(void);
int accept_client(int server_fd);

#endif

