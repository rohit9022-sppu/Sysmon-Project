#ifndef PROC_H
#define PROC_H

#define MAX_PROCESSES 4096

typedef struct {
    int pid;
    int ppid;
    char name[256];
    char state;

    long utime;
    long stime;
    long rss_kb;

    double cpu_percent;
} process_t;

int read_processes(process_t *list);
long read_total_cpu_time(void);
int get_cpu_count(void);

#endif

