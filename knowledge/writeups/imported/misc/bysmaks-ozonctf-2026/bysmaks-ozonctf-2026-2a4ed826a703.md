# update check

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3CB3B99F773C1918`
> Repository: bysmaks/OzonCTF-2026
> Original path: misc/sector-b7/deploy/levels/level9.1/update-check.c
> Source: https://github.com/bysmaks/OzonCTF-2026/blob/22aac9853fdfd7b15458e4305df45b106a5b70d4/misc/sector-b7/deploy/levels/level9.1/update-check.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** OzonCTF 2026
**Difficulty:** 

## Description

include  include  include  include  include  include  include  include  define CONFIG_PATH "/opt/update-svc/.deploy_config" define LOG_PATH    "/var/log/update-check.log"

## Concept

include  include  include  include  include  include  include  include  define CONFIG_PATH "/opt/update-svc/.deploy_config" define LOG_PATH    "/var/log/update-check.log"

## Objective

Use the documented update check script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- update check
- miscellaneous

## Tools

file, openssl

## Phases

### analysis: Review the documented script

include  include  include  include  include  include  include  include  define CONFIG_PATH "/opt/update-svc/.deploy_config" define LOG_PATH    "/var/log/update-check.log"

**Expected:** The script's inputs and assumptions match the target.

### exploitation: update check

Run the documented update check script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 

#define CONFIG_PATH "/opt/update-svc/.deploy_config"
#define LOG_PATH    "/var/log/update-check.log"

static const char *packages[] = {
    "openssh-server", "libpam-modules", "coreutils", "libc6",
    "openssl", "libssl3", "bash", "procps", "systemd",
    "apt", "dpkg", "tar", "gzip", "login", "passwd"
};
static const int num_packages = sizeof(packages) / sizeof(packages[0]);

static void write_log(const char *message) {
    FILE *log = fopen(LOG_PATH, "a");
    if (!log) return;

    time_t now = time(NULL);
    struct tm *tm = localtime(&now);
    char ts[64];
    strftime(ts, sizeof(ts), "%Y-%m-%d %H:%M:%S", tm);

    fprintf(log, "[%s] update-check: %s\n", ts, message);
    fclose(log);
}

static int count_installed_packages(void) {
    int count = 0;
    DIR *d = opendir("/var/lib/dpkg/info");
    if (!d) return -1;
    struct dirent *ent;
    while ((ent = readdir(d)) != NULL) {
        size_t len = strlen(ent->d_name);
        if (len > 5 && strcmp(ent->d_name + len - 5, ".list") == 0)
            count++;
    }
    closedir(d);
    return count;
}

static void check_disk_space(char *buf, size_t sz) {
    struct statvfs st;
    if (statvfs("/", &st) == 0) {
        unsigned long free_mb = (st.f_bavail * st.f_frsize) / (1024 * 1024);
        snprintf(buf, sz, "disk: %lu MB available", free_mb);
    } else {
        snprintf(buf, sz, "disk: unable to read");
    }
}

int main(void) {
    int config_fd = open(CONFIG_PATH, O_RDONLY);
    if (config_fd  0) {
        snprintf(msg, sizeof(msg), "tracking %d installed packages", installed);
        write_log(msg);
    }

    unsigned int cycle = 0;

    while (1) {
        cycle++;
        snprintf(msg, sizeof(msg), "[cycle %u] checking repositories for updates...", cycle);
        write_log(msg);

        for (int i = 0; i < num_packages; i++) {
            usleep(200000 + (rand() % 300000));
        }

        int idx = rand() % num_packages;
        snprintf(msg, sizeof(msg), "[cycle %u] %d/%d packages verified, latest: %s",
                 cycle, num_packages, num_packages, packages[idx]);
        write_log(msg);

        if (cycle % 3 == 0) {
            check_disk_space(msg, sizeof(msg));
            write_log(msg);
        }

        if (cycle % 5 == 0) {
            installed = count_installed_packages();
            snprintf(msg, sizeof(msg), "package index refreshed: %d entries", installed);
            write_log(msg);
        }

        snprintf(msg, sizeof(msg), "[cycle %u] all packages up to date, next check in 60s", cycle);
        write_log(msg);

        sleep(60);
    }

    close(config_fd);
    return EXIT_SUCCESS;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `bysmaks/OzonCTF-2026`
- Path: `misc/sector-b7/deploy/levels/level9.1/update-check.c`
- Commit: `22aac9853fdfd7b15458e4305df45b106a5b70d4`
- URL: https://github.com/bysmaks/OzonCTF-2026/blob/22aac9853fdfd7b15458e4305df45b106a5b70d4/misc/sector-b7/deploy/levels/level9.1/update-check.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
