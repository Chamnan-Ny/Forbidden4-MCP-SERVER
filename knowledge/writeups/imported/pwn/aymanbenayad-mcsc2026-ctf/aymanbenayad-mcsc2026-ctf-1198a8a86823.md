# loader

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0A664F4170EBD93E`
> Repository: aymanbenayad/MCSC2026-CTF
> Original path: pwn/open_mind/loader.c
> Source: https://github.com/aymanbenayad/MCSC2026-CTF/blob/5aa8c46c6475c32779b0983423874246b7aa6ff8/pwn/open_mind/loader.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** MCSC 2026 CTF
**Difficulty:** 

## Description

define _FILE_OFFSET_BITS 64 define _LARGEFILE_SOURCE define _LARGEFILE64_SOURCE include  include  include  include  include  include  include  include  include

## Concept

define _FILE_OFFSET_BITS 64 define _LARGEFILE_SOURCE define _LARGEFILE64_SOURCE include  include  include  include  include  include  include  include  include

## Objective

Use the documented loader script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- loader
- binary_exploitation
- Node.js

## Tools

file

## Phases

### analysis: Review the documented script

define _FILE_OFFSET_BITS 64 define _LARGEFILE_SOURCE define _LARGEFILE64_SOURCE include  include  include  include  include  include  include  include  include

**Expected:** The script's inputs and assumptions match the target.

### exploitation: loader

Run the documented loader script with challenge-specific values.

```c
#define _FILE_OFFSET_BITS 64
#define _LARGEFILE_SOURCE
#define _LARGEFILE64_SOURCE

#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 

pid_t global_open_mind_pid = 0;

void init() {
    setvbuf(stdin, NULL, _IONBF, 0);
    setvbuf(stdout, NULL, _IONBF, 0);
    setvbuf(stderr, NULL, _IONBF, 0);
}

void strip_newline(char *s) {
    s[strcspn(s, "\n\r")] = '\0';
}

int is_numeric_pid(const char *pid) {
    if (!pid || *pid == '\0') return 0;
    while (*pid) {
        if (!isdigit((unsigned char)*pid)) return 0;
        pid++;
    }
    return 1;
}

int is_allowed_node(const char *node) {
    const char *whitelist[] = {
        "comm", "stat", "statm", "sched", 
        "maps", "mounts", "wchan", "mem", 
        NULL
    };
    if (!node) return 0;
    for (int i = 0; whitelist[i] != NULL; i++) {
        if (strcmp(node, whitelist[i]) == 0) return 1;
    }
    return 0;
}

void dump_process_node(const char *pid, const char *node) {
    char path[256] = {0};
    char buffer[8192] = {0};
    char addr_buf[32] = {0};
    unsigned long long offset = 0;
    FILE *fp;

    if (!pid || !node) return;

    if (strcmp(node, "mem") == 0) {
        printf("For security reason, you can't use this node on other procs, this will process /proc/self/mem\n");
        printf("Start address in hex: ");
        fflush(stdout);
        if (fgets(addr_buf, sizeof(addr_buf), stdin) != NULL) {
            offset = strtoull(addr_buf, NULL, 16);
        }
        snprintf(path, sizeof(path), "/proc/self/mem");
    } else {
        snprintf(path, sizeof(path), "/proc/%s/%s", pid, node);
    }

    fp = fopen(path, "rb");
    
    if (fp) {
        if (strcmp(node, "mem") == 0 && offset > 0) {
            if (fseeko(fp, (off_t)offset, SEEK_SET) != 0) {
                fclose(fp);
                return;
            }
        }
        
        size_t n = fread(buffer, 1, sizeof(buffer), fp);
        if (n > 0) {
            fwrite(buffer, 1, n, stdout);
            fflush(stdout);
        }
        fclose(fp);
    }
}

int is_numeric_dir(const char *name) {
    if (!name || *name == '\0') {
        return 0;
    }
    while (*name) {
        if (!isdigit((unsigned char)*name)) {
            return 0;
        }
        name++;
    }
    return 1;
}

void fetch_process_name(const char *pid, char *name_buf, size_t buf_size) {
    char path[256] = {0};
    FILE *fp;

    if (!name_buf || buf_size == 0) return;

    snprintf(path, sizeof(path), "/proc/%s/comm", pid);
    fp = fopen(path, "r");
    
    if (fp) {
        if (fgets(name_buf, buf_size, fp) != NULL) {
            size_t len = strlen(name_buf);
            if (len > 0 && name_buf[len - 1] == '\n') {
                name_buf[len - 1] = '\0';
            }
        } else {
            strncpy(name_buf, "unknown", buf_size - 1);
            name_buf[buf_size - 1] = '\0';
        }
        fclose(fp);
    } else {
        strncpy(name_buf, "unknown", buf_size - 1);
        name_buf[buf_size - 1] = '\0';
    }
}

void list_active_processes() {
    struct dirent *entry;
    DIR *dp;
    char cmd_buf[256] = {0};

    dp = opendir("/proc");
    if (!dp) {
        return;
    }

    printf("%-8s %s\n", "PID", "CMD");
    fflush(stdout);

    while ((entry = readdir(dp)) != NULL) {
        if (entry->d_type == DT_DIR && is_numeric_dir(entry->d_name)) {
            fetch_process_name(entry->d_name, cmd_buf, sizeof(cmd_buf));
            printf("%-8s %s\n", entry->d_name, cmd_buf);
            fflush(stdout);
        }
    }

    closedir(dp);
}

void do_list() {
    printf("\nModule: proc_list\n");
    printf("Role: Lists active process IDs and names.\n");
    fflush(stdout);
    
    pid_t child = fork();
    if (child == 0) {
        list_active_processes();
        exit(0);
    }
    waitpid(child, NULL, 0);
}

void do_info() {
    char pid_buf[16] = {0};
    char node_buf[16] = {0};
    
    printf("\nModule: proc_info\n");
    printf("Role: Extracts specific data nodes (/proc/pid/node) from a process.\n");
    
    printf("Target PID: ");
    fflush(stdout);
    if (fgets(pid_buf, sizeof(pid_buf), stdin)) strip_newline(pid_buf);

    printf("Target Node: ");
    fflush(stdout);
    if (fgets(node_buf, sizeof(node_buf), stdin)) strip_newline(node_buf);

    pid_t child = fork();
    if (child == 0) {
        if (!is_numeric_pid(pid_buf)) exit(1);
        if (!is_allowed_node(node_buf)) exit(1);
        dump_process_node(pid_buf, node_buf);
        exit(0);
    }
    waitpid(child, NULL, 0);
}

void do_open_mind() {
    if (global_open_mind_pid != 0) {
        printf("Module already initialized.\n");
        fflush(stdout);
        return;
    }

    printf("\nModule: open_mind\n");
    printf("Status: Initializing...\n");
    fflush(stdout);
    
    global_open_mind_pid = fork();
    if (global_open_mind_pid == 0) {
        char *args[] = {"./open_mind", NULL};
        execv("./open_mind", args);
        exit(0);
    }

    sleep(1);
    kill(global_open_mind_pid, SIGSTOP);
    waitpid(global_open_mind_pid, NULL, WUNTRACED);
}

void do_resume_and_execute() {
    if (global_open_mind_pid == 0) {
        printf("Error: Module not initialized.\n");
        fflush(stdout);
        return;
    }

    printf("Resuming module execution...\n");
    fflush(stdout);
    kill(global_open_mind_pid, SIGCONT);
    
    int status;
    waitpid(global_open_mind_pid, &status, 0);
    
    printf("Module execution finished. Shutting down loader.\n");
    fflush(stdout);
    exit(0);
}

void menu() {
    char choice_buf[16] = {0};
    printf("1. Launch Process List\n");
    printf("2. Launch Process Inspector\n");
    printf("3. Launch Process Terminator\n");
    printf("4. Initialize Open Mind\n");
    printf("5. Resume and Execute Open Mind\n");
    printf("6. Exit\n> ");
    fflush(stdout);

    if (!fgets(choice_buf, sizeof(choice_buf), stdin)) exit(0);

    if (choice_buf[0] == '1') do_list();
    else if (choice_buf[0] == '2') do_info();
    else if (choice_buf[0] == '3') {
        printf("\nModule: proc_kill\nDisabled for security reasons.\n");
    }
    else if (choice_buf[0] == '4') do_open_mind();
    else if (choice_buf[0] == '5') do_resume_and_execute();
    else if (choice_buf[0] == '6') {
        printf("\nShutting down...\n");
        fflush(stdout);
        exit(0);
    }
}

int main() {
    init();
    
    alarm(60); 
    
    while (1) {
        menu();
        printf("\n");
        fflush(stdout);
    }
    
    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `aymanbenayad/MCSC2026-CTF`
- Path: `pwn/open_mind/loader.c`
- Commit: `5aa8c46c6475c32779b0983423874246b7aa6ff8`
- URL: https://github.com/aymanbenayad/MCSC2026-CTF/blob/5aa8c46c6475c32779b0983423874246b7aa6ff8/pwn/open_mind/loader.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
