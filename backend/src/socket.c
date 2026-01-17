#include "socket.h"
#include <sys/socket.h>
#include <sys/un.h>
#include <unistd.h>
#include <string.h>
#include <stdio.h>
#include <stdlib.h>

//create socket binds to filepath and listens to frontend for commands 
int create_server_socket(void) {
    int fd;
    struct sockaddr_un addr;

    unlink(SOCKET_PATH);

    fd = socket(AF_UNIX, SOCK_STREAM, 0);
    if (fd < 0) {
        perror("socket");
        exit(1);
    }

    memset(&addr, 0, sizeof(addr));
    addr.sun_family = AF_UNIX;
    strncpy(addr.sun_path, SOCKET_PATH, sizeof(addr.sun_path) - 1);

    if (bind(fd, (struct sockaddr *)&addr, sizeof(addr)) < 0) {
        perror("bind");
        exit(1);
    }
    
    if (listen(fd, 5) < 0) {
        perror("listen");
        exit(1);
    }

    return fd;
}

//accept conncection from frontend
int accept_client(int server_fd) {
    return accept(server_fd, NULL, NULL);
}

