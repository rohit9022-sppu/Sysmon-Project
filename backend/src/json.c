#include "json.h"
#include <stdio.h>
#include <string.h>

// this file gets a list of process and actually build them to json format to send to frontend. 
// it includes all calculated cpu and ram status of each process 

void build_json(char *buf, int size, process_t *list, int count) {
    snprintf(buf, size,
        "{ \"root_pid\": 1, \"processes\": [");

    for (int i = 0; i < count; i++) {
        char item[512];

        snprintf(item, sizeof(item),
            "%s{ \"pid\": %d, \"ppid\": %d, "
            "\"name\": \"%s\", \"state\": \"%c\", "
            "\"cpu\": %.2f, \"rss_kb\": %ld }",
            (i == 0 ? "" : ","),
            list[i].pid,
            list[i].ppid,
            list[i].name,
            list[i].state,
            list[i].cpu_percent,
            list[i].rss_kb
        );

        strncat(buf, item, size - strlen(buf) - 1);
    }

    strncat(buf, "] }", size - strlen(buf) - 1);
}

