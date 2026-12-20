# Boston Key Party CTF 2016 : More Like ZKP

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6D2AEE0F375133BF`
> Repository: ctfs/write-ups-2016
> Original path: boston-key-party-2016/crypto/more-like-zkp-4/README.md
> Source: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/boston-key-party-2016/crypto/more-like-zkp-4/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Boston Key Party 2016
**Difficulty:** 

## Description

by LosFuzzys The proof is based on a three-colored graph, where the graph was given, but the colors not. graph.txt: In the proving step, the colors (AES encrypted) have to be sent to the verifier. The verifier selects one random edge, asks for the keys, and checks if the vertices on the edge have the same color. If not, the process is repeated 1000 times. A successful proof is rewarded with the flag. Our first try was to connect the prover and verifier with netcat: But the prover sets some bytes, that the verifier doesn't accept. But worse, the prover answers with random colors! So a complete new attempt must be found. Thanks to @meisterluk, we found out, that a SAT solver is useful for grap

## Concept

by LosFuzzys The proof is based on a three-colored graph, where the graph was given, but the colors not. graph.txt: In the proving step, the colors (AES encrypted) have to be sent to the verifier. The verifier selects one random edge, asks for the keys, and checks if the vertices on the edge have the same color. If not, the process is repeated 1000 times. A successful proof is rewarded with the flag. Our first try was to connect the prover and verifier with netcat: But the prover sets some bytes, that the verifier doesn't accept. But worse, the prover answers with random colors! So a complete new attempt must be found. Thanks to @meisterluk, we found out, that a SAT solver is useful for grap

## Objective

Reproduce the documented solution for Boston Key Party CTF 2016 : More Like ZKP and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

netcat, python, pycryptodome

## Phases

### analysis: Write-up

by LosFuzzys The proof is based on a three-colored graph, where the graph was given, but the colors not. graph.txt: In the proving step, the colors (AES encrypted) have to be sent to the verifier. The verifier selects one random edge, asks for the keys, and checks if the vertices on the edge have the same color. If not, the process is repeated 1000 times. A successful proof is rewarded with the flag. Our first try was to connect the prover and verifier with netcat: But the prover sets some bytes

Documented artifact:
# 683
129 495
129 613
1 2
2 489
2 507
3 507
3 495
495 613
215 489
215 613
...

### analysis: Write-up (command 2)

by LosFuzzys The proof is based on a three-colored graph, where the graph was given, but the colors not. graph.txt: In the proving step, the colors (AES encrypted) have to be sent to the verifier. The verifier selects one random edge, asks for the keys, and checks if the vertices on the edge have the same color. If not, the process is repeated 1000 times. A successful proof is rewarded with the flag. Our first try was to connect the prover and verifier with netcat: But the prover sets some bytes

```go
func handle_connection(conn net.Conn) {
    defer func() {
        e := recover()
        if e != nil {
            if uerr, ok := e.(UserError); ok {
                conn.Write([]byte(uerr.Error()))
            }
        }
        conn.Close()
    }()

    successes := 0
    for {
        // Get the colors
        ciphers := get_colors(conn)
        // Send a challenge (pair of vertices)
        v1, v2 := gen_challenge()
        send_challenge(conn, Edge{v1, v2})
        // Get the AES keys
        k1, k2 := get_keys(conn)
        if decrypt(ciphers[v1], k1) == decrypt(ciphers[v2], k2) {
            // Colors don't match!
            panic(UserError{"Those are the same color!"})
            return;
        }
        successes += 1
        if successes == THRESHOLD {
            // Okay, I believe you
            conn.Write([]byte("<REDACTED_FLAG>"));
            conn.Close()
            return
        }
    }
}
```

### analysis: Write-up (command 3)

by LosFuzzys The proof is based on a three-colored graph, where the graph was given, but the colors not. graph.txt: In the proving step, the colors (AES encrypted) have to be sent to the verifier. The verifier selects one random edge, asks for the keys, and checks if the vertices on the edge have the same color. If not, the process is repeated 1000 times. A successful proof is rewarded with the flag. Our first try was to connect the prover and verifier with netcat: But the prover sets some bytes

Documented artifact:
mkfifo backpipe
nc {target_ip} 32794 0backpipe

## Source

- Repository: `ctfs/write-ups-2016`
- Path: `boston-key-party-2016/crypto/more-like-zkp-4/README.md`
- Commit: `c7fa308d7bec1c276edaed93905e8605ed199aaf`
- URL: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/boston-key-party-2016/crypto/more-like-zkp-4/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
