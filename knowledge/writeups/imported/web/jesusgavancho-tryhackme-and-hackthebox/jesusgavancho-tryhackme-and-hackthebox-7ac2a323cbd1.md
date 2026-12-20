# Kubernetes for Everyone

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-83B0D677C5D94F59`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Kubernetes for Everyone.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Kubernetes%20for%20Everyone.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Unknown
**Difficulty:** 

## Description

Start Machine To access a cluster, you need to know the location of the K8s cluster and have credentials to access it. Compromise the cluster and best of luck. Use Nmap to find open ports and gain a foothold by exploiting a vulnerable service. If you are new at Nmap, take a look at the Nmap room. Answer the questions below Find the username? vagrant* Find the password? hereiamatctf907*

## Concept

Start Machine To access a cluster, you need to know the location of the K8s cluster and have credentials to access it. Compromise the cluster and best of luck. Use Nmap to find open ports and gain a foothold by exploiting a vulnerable service. If you are new at Nmap, take a look at the Nmap room. Answer the questions below Find the username? vagrant* Find the password? hereiamatctf907*

## Objective

Reproduce the documented solution for Kubernetes for Everyone and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Access the Cluster
- Your Secret Crush
- Game of Pods
- Hack a Job at FANG

## Tools

nmap, curl, python, strings, file, john, cyberchef, git, docker

## Phases

### analysis: Access the Cluster

Start Machine To access a cluster, you need to know the location of the K8s cluster and have credentials to access it. Compromise the cluster and best of luck. Use Nmap to find open ports and gain a foothold by exploiting a vulnerable service. If you are new at Nmap, take a look at the Nmap room. Answer the questions below Find the username? vagrant* Find the password? hereiamatctf907*

**Expected:** ┌──(kali㉿kali)-[~]
└─$ rustscan -a {target_ip} --ulimit 5500 -b 65535 -- -A -Pn
.----. .-. .-. .----..---.  .----. .---.   .--.  .-. .-.
| {}  }| { } |{ {__ {_   _}{ {__  /  ___} / {} \ |  `| |
| .-. \| {_} |.-._} } | |  .-._} }\     }/  /\  \| |\  |
`-' `-'`-----'`----'  `-'  `----'  `---' `-'  `-'`-' `-'
The Modern Day Port Scanner.
________________________________________
: https://discord.gg/GFrQsGy           :
: https://github.com/RustScan/RustScan :
 --------------------------------------
Real hackers hack time ⌛

[~] The config file is expected to be at "/home/kali/.rustscan.toml"
[~] Automatically increasing ulimit value to 5500.
[!] File limit is lower than default batch size. Consider upping with --ulimit. May cause harm to sensitive servers
Open {target_ip}:22
Open {target_ip}:111
Open {target_ip}:3000
Open {target_ip}:5000
Open {target_ip}:6443
[~] Starting Script(s)
[>] Script to be run Some("nmap -vvv -p {{port}} {{ip}}")

Host discovery disabled (-Pn). All ad

### analysis: Your Secret Crush

If you want to keep a secret, you must also hide it from yourself. Find the secret! Answer the questions below What secret did you find? <REDACTED_FLAG>*

**Expected:** ┌──(kali㉿kali)-[~]
└─$ ssh grafana@{target_ip}           
The authenticity of host '{target_ip} ({target_ip})' can't be established.
ED25519 key fingerprint is SHA256:VPx7mYuBsJ55P9/hfFuuYIjMx9XjpMRWIy4wC5fiG4Y.
This host key is known by the following other names/addresses:
    ~/.ssh/known_hosts:15: [hashed name]
Are you sure you want to continue connecting (yes/no/[fingerprint])? yes
Warning: Permanently added '{target_ip}' (ED25519) to the list of known hosts.
grafana@{target_ip}'s password: <REDACTED_SECRET>
Permission denied, please try again.
grafana@{target_ip}'s password: 

                                                                                                                                          
<REDACTED_SECRET>
└─$ ssh vagrant@{target_ip}
vagrant@{target_ip}'s password: <REDACTED_SECRET>
Welcome to Ubuntu 18.04.3 LTS (GNU/Linux 4.15.0-58-generic x86_64)

 * Documentation:  https://help.ubuntu.com
 * Management:     https://landscape.canonical.com

### analysis: Game of Pods

_Pods_ are the smallest deployable units of computing that you can create and manage in Kubernetes. A _Pod_ (as in a pod of whales or pea pod) is a group of one or more containers, with shared storage and network resources, and a specification for how to run the containers. Find the Pod flag! Answer the questions below What is the Pod flag? <REDACTED_FLAG>*

**Expected:** https://cloud.hacktricks.xyz/pentesting-cloud/kubernetes-pentesting/attacking-kubernetes-from-inside-a-pod?q=%2Fvar%2Flib

root@johnny:~/.ssh# k0s kubectl get pods --help
Display one or many resources.

 Prints a table of the most important information about the specified resources. You can filter the list using a label
selector and the --selector flag. If the desired resource type is namespaced you will only see results in your current
namespace unless you pass --all-namespaces.

 By specifying the output as 'template' and providing a Go template as the value of the --template flag, you can filter
the attributes of the fetched resources.

Use "kubectl api-resources" for a complete list of supported resources.

Examples:
  # List all pods in ps output format
  kubectl get pods
  
  # List all pods in ps output format with more information (such as node name)
  kubectl get pods -o wide
  
  # List a single replication controller with specified NAME in ps output format
  kubectl get repl

### analysis: Hack a Job at FANG

You have been shortlisted and you have upcoming interview rounds for a FANG company! Find the secret that has been left behind. I hope you have learned a lot through the challenges. Thank you so much for doing my first room and I want to personally thank kiransau. Feel free to provide feedback via Twitter. Answer the questions below What's the secret to the FANG interview? chidori* [[0day]]

Documented artifact:
https://kubernetes.io/docs/concepts/workloads/controllers/job/

root@johnny:/var/lib/k0s/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/38/fs/home/ubuntu/jokes# k0s kubectl get pods -A
NAMESPACE     NAME                              READY   STATUS      RESTARTS   AGE
internship    internship-job-5drbm              0/1     Completed   0          332d
kube-system   kube-router-vsq85                 1/1     Running     0          332d
kube-system   metrics-server-74c967d8d4-pvv8l   1/1     Running     0          332d
kube-system   kube-api                          1/1     Running     0          332d
kube-system   coredns-6d9f49dcbb-9vbff          1/1     Running     0          332d
kube-system   kube-proxy-jws4q                  1/1     Running     0          332d

root@johnny:/var/lib/k0s/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/38/fs/home/ubuntu/jokes# k0s kubectl get jobs --namespace=internship -o json
{
    "apiVersion": "v1",
    "items": [
        {
            "apiVersion": "batch/v1",
            "kind": "Job",
            "metadat

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Kubernetes for Everyone.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Kubernetes%20for%20Everyone.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
