#include "proc.h"
#include <dirent.h> // directory operations
#include <ctype.h>  
#include <stdio.h> 
#include <stdlib.h>  
#include <string.h> 
#include <unistd.h>

// to check if string has only digit 
static int is_number(const char *s)
 {
    while (*s) {
        if (!isdigit(*s))
            return 0;
        s++;
    }
    return 1;
}
// reads memory usage of process 
//rss resident set size 
static long read_rss_kb(int pid) 
{
    char path[256];
    snprintf(path, sizeof(path), "/proc/%d/status", pid);

    FILE *fp = fopen(path, "r");
    if (!fp) { return 0;}
    
    char line[256];
    long rss = 0;

    while (fgets(line, sizeof(line), fp)) 
    {
        if (sscanf(line, "VmRSS: %ld kB", &rss) == 1)
            break;
    }

    fclose(fp);
    return rss;//memory usage in KB's
}

// CPU helping functions Reads total CPU time used by the entire system since boot
long read_total_cpu_time(void) {
    FILE *fp = fopen("/proc/stat", "r");
    if (!fp)
        return 0;

    char cpu[8];
    long user, nice, system, idle, iowait, irq, softirq, steal;

    (void)fscanf(fp, "%s %ld %ld %ld %ld %ld %ld %ld %ld",
           cpu, &user, &nice, &system, &idle,
           &iowait, &irq, &softirq, &steal);

    fclose(fp);

    return user + nice + system + idle + iowait + irq + softirq + steal;
}
//number of cpu cores active 
int get_cpu_count(void) {
    return sysconf(_SC_NPROCESSORS_ONLN);
}

//  process scan  and read and return count of process
int read_processes(process_t *list) {
    DIR *dir;
    struct dirent *entry;
    int count = 0;

    dir = opendir("/proc");
    if (!dir)
        return 0;

    while ((entry = readdir(dir)) != NULL && count < MAX_PROCESSES)
    {
        if (!is_number(entry->d_name))
            continue;

        int pid = atoi(entry->d_name);
        char path[256];
        snprintf(path, sizeof(path), "/proc/%d/stat", pid);

        FILE *fp = fopen(path, "r");
        if (!fp)
            continue;

        process_t *p = &list[count];

        (void)fscanf(fp,
            "%d %255s %c %d "
            "%*d %*d %*d %*d %*u "
            "%*u %*u %*u %*u "
            "%ld %ld",
            &p->pid,
            p->name,
            &p->state,
            &p->ppid,
            &p->utime,//cpu time in user mode
            &p->stime // cpu time in kernel mode
        );

        fclose(fp);

        p->rss_kb = read_rss_kb(pid); // rss ram occupied by proc
        p->cpu_percent = 0.0;   // set later

        count++;
    }

    closedir(dir);
    return count;
}