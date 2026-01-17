#include <signal.h> // process control kill..
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/socket.h> // socket-related types..
#include <unistd.h> // read,write..

#include "json.h"
#include "proc.h"
#include "socket.h"

#define BUF_SIZE 65536 // safe size as 64 KB

// CPU storage prev list to help count cpu usage 
static long prev_total_cpu = 0;
static process_t prev_procs[MAX_PROCESSES];
static int prev_count = 0;

static process_t* find_prev(int pid)
// helper func to check previous cpu usage of each proc difference if present 
{
    for (int i = 0; i < prev_count; i++) {
        if (prev_procs[i].pid == pid)
            return &prev_procs[i];
    }
    return NULL;
}

int main()
{
    int server_fd = create_server_socket(); 
    // create socket..bind to sysmon.sock..and start listening
    printf("Backend running on %s\n", SOCKET_PATH);

    while (1) {
        int client_fd = accept_client(server_fd);//create new socket 
        if (client_fd < 0)
            continue;

        char cmd[128] = { 0 }; //to initialize 128bytes all ['\0','\0','\0',..]
        (void)read(client_fd, cmd, sizeof(cmd));
        //read commands from frontend and store in cmd 
        
        if (strncmp(cmd, "GET_PROCESSES", 13) == 0)
        {
            process_t curr[MAX_PROCESSES]; // process til 4kb 
            int count = read_processes(curr); //no of process 
            
            //storing cpu timing 
            long total_cpu = read_total_cpu_time(); 
            long delta_total = total_cpu - prev_total_cpu;
            int cpu_count = get_cpu_count();
            //to copmpute process cpu% for each 
            for (int i = 0; i < count; i++)
            {
                process_t* old = find_prev(curr[i].pid);
                if (old && delta_total > 0) 
                {
                    long proc_delta = (curr[i].utime + curr[i].stime) - (old->utime + old->stime);

                    curr[i].cpu_percent = (double)proc_delta / delta_total * 100.0 * cpu_count;
                }
            }
            // saving this curr cpu as prev cpu 
            memcpy(prev_procs, curr, sizeof(process_t) * count);
            prev_count = count;
            prev_total_cpu = total_cpu;

            char json[BUF_SIZE] = { 0 }; 
            //converting process arrays to json
            build_json(json, sizeof(json), curr, count);

            (void)write(client_fd, json, strlen(json));//send json 
            shutdown(client_fd, SHUT_WR);
        } 
        // if command to kill a process .. using signal.h file 
        else if (strncmp(cmd, "KILL", 4) == 0) 
        {
            int pid = atoi(cmd + 5);
            int res = kill(pid, SIGKILL);
            (void)write(client_fd, res == 0 ? "OK" : "ERROR", res == 0 ? 2 : 5);
        }
        // if command to stop the process 
        else if (strncmp(cmd, "STOP", 4) == 0)
        {
            int pid = atoi(cmd + 5);
            int res = kill(pid, SIGSTOP);
            (void)write(client_fd, res == 0 ? "OK" : "ERROR", res == 0 ? 2 : 5);
        }
        // to resume a given process 
        else if (strncmp(cmd, "RESUME", 6) == 0) 
        {
            int pid = atoi(cmd + 7);
            int res = kill(pid, SIGCONT);
            (void)write(client_fd, res == 0 ? "OK" : "ERROR", res == 0 ? 2 : 5);
        }

        close(client_fd);
    }
}
