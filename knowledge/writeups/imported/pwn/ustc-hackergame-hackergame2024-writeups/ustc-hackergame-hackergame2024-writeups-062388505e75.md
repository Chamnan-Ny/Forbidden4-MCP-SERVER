# 看不见的彼方：交换空间

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EB104A17E067BA7D`
> Repository: USTC-Hackergame/hackergame2024-writeups
> Original path: official/看不见的彼方：交换空间/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/official/看不见的彼方：交换空间/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

题目分类：general 题目分值：小菜一碟（200）+ 捉襟见肘（250） 两年过去了，今年，Alice 和 Bob 再次来到了 Hackergame 的赛场上。这一次，他们需要在各自的 chroot(2) 的限制下，将自己手头 tmpfs 里面（比较大的）文件交给对方。 好消息是，这次没有额外的 seccomp(2) 限制，但是，他们所处的容器环境的 rootfs 是只读的，并且内存也是有限的，所以如果再复制一份的话，整个容器就会被杀死。Alice 和 Bob 希望请你帮助他们解决这个难题。 对于本题的第一小题，两个文件（/home/pwn/A/space/file 和 /home/pwn/B/space/file）大小均为 128 MiB。你需要在你的程序运行完成后使两者的内容互换。 对于本题的第二小题，Alice 有一个 128 MiB 的文件（/home/pwn/A/space/file），Bob 有两个 64 MiB 的文件（/home/pwn/B/space/file1 和 /home/pwn/B/space/file2）。你需要在你的程序运行完成后实现（原始文件 -> 交换后的文件）： /home/pwn/A/space/file -> /home/pwn/B/space/file /home/pwn/B/space/file1 -> /home/pwn/A/space/file1 /home/pwn/B/space/file2 -> /home/pwn/A/space/file2 容器内存限制 316 MiB，你提交的程序文件会复制为两份，分别占用一份内存空间

## Concept

题目分类：general 题目分值：小菜一碟（200）+ 捉襟见肘（250） 两年过去了，今年，Alice 和 Bob 再次来到了 Hackergame 的赛场上。这一次，他们需要在各自的 chroot(2) 的限制下，将自己手头 tmpfs 里面（比较大的）文件交给对方。 好消息是，这次没有额外的 seccomp(2) 限制，但是，他们所处的容器环境的 rootfs 是只读的，并且内存也是有限的，所以如果再复制一份的话，整个容器就会被杀死。Alice 和 Bob 希望请你帮助他们解决这个难题。 对于本题的第一小题，两个文件（/home/pwn/A/space/file 和 /home/pwn/B/space/file）大小均为 128 MiB。你需要在你的程序运行完成后使两者的内容互换。 对于本题的第二小题，Alice 有一个 128 MiB 的文件（/home/pwn/A/space/file），Bob 有两个 64 MiB 的文件（/home/pwn/B/space/file1 和 /home/pwn/B/space/file2）。你需要在你的程序运行完成后实现（原始文件 -> 交换后的文件）： /home/pwn/A/space/file -> /home/pwn/B/space/file /home/pwn/B/space/file1 -> /home/pwn/A/space/file1 /home/pwn/B/space/file2 -> /home/pwn/A/space/file2 容器内存限制 316 MiB，你提交的程序文件会复制为两份，分别占用一份内存空间

## Objective

Reproduce the documented solution for 看不见的彼方：交换空间 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Flag 1
- Flag 1 (command 2)
- Flag 2
- Flag 2 (command 2)

## Tools

file

## Phases

### flag_recovery: Flag 1

Flag 1 可以用很简单的方式处理：Alice 和 Bob 分别作为 HTTP client 和 server，每一轮互相传 1M 数据，传 128 轮就好了。本题解为了方便，直接用 Golang 写了： Client: Server: 需要注意的是： Go 默认编译的二进制很大，除了加上 -ldflags "-s -w" 以外，还需要用 upx 再压缩一下，才能满足上传大小约束。 运行环境的 PID 数量和内存有限制，因此需要用 runtime.GOMAXPROCS(2) 和 debug.SetMemoryLimit(10485760) 压一下运行时的线程和内存使用。

```go
// client.go
package main

import (
	"bytes"
	"fmt"
	"io"
	"log"
	"net/http"
	"os"
	"runtime"
	"runtime/debug"
	"time"
)

const (
	DataSize    = 1 << 20 // 1MB
	TotalRounds = 128
	ServerURL   = "http://127.0.0.1:8080/exchange"
)

func main() {
	runtime.GOMAXPROCS(2)
	debug.SetMemoryLimit(10485760)

	client := &http.Client{}
	file, err := os.OpenFile("/space/file", os.O_RDWR, 0644)
	if err != nil {
		panic(err)
	}
	defer file.Close()

	time.Sleep(1 * time.Second)

	buffer := make([]byte, DataSize)

	for i := 1; i <= TotalRounds; i++ {
		n, err := file.Read(buffer)
		if err != nil || n != DataSize {
			panic(err)
		}
		req, err := http.NewRequest("POST", ServerURL, bytes.NewReader(buffer))
		if err != nil {
			log.Fatalf("%d new request failed: %v", i, err)
		}
		req.Header.Set("Content-Type", "application/octet-stream")
		req.ContentLength = DataSize

		resp, err := client.Do(req)
		if err != nil {
			log.Fatalf("%d send failed: %v", i, err)
		}

		responseData := make([]byte, DataSize)
		n, err = io.ReadFull(resp.Body, responseData)
		resp.Body.Close()
		if err != nil {
			log.Fatalf("%d read failed: %v", i, err)
		}
		if n != DataSize {
			log.Fatalf("%d read size not match", i)
		}

		_, err = file.Seek(-int64(n), io.SeekCurrent)
		if err != nil {
			panic(err)
		}
		_, err = file.Write(responseData)
		if err != nil {
			panic(err)
		}

		fmt.Printf("%d succeed.\n", i)
	}

	fmt.Println("Done!")
}
```

### flag_recovery: Flag 1 (command 2)

Flag 1 可以用很简单的方式处理：Alice 和 Bob 分别作为 HTTP client 和 server，每一轮互相传 1M 数据，传 128 轮就好了。本题解为了方便，直接用 Golang 写了： Client: Server: 需要注意的是： Go 默认编译的二进制很大，除了加上 -ldflags "-s -w" 以外，还需要用 upx 再压缩一下，才能满足上传大小约束。 运行环境的 PID 数量和内存有限制，因此需要用 runtime.GOMAXPROCS(2) 和 debug.SetMemoryLimit(10485760) 压一下运行时的线程和内存使用。

```go
// server.go
package main

import (
	"errors"
	"io"
	"log"
	"net/http"
	"os"
	"runtime"
	"runtime/debug"
)

const (
	DataSize     = 1 << 20 // 1MB
	TotalRounds  = 128
	Port         = ":8080"
	EndpointPath = "/exchange"
)

var file *os.File
var cnt = 0

func exchangeHandler(w http.ResponseWriter, r *http.Request) {
	buffer := make([]byte, DataSize)
	n, err := file.Read(buffer)
	if err != nil {
		panic(err)
	}
	if n != DataSize {
		panic(errors.New("n != DataSize"))
	}
	_, err = file.Seek(-int64(n), io.SeekCurrent)
	if err != nil {
		panic(err)
	}

	if r.Method != http.MethodPost {
		http.Error(w, "not allowed", http.StatusMethodNotAllowed)
		return
	}

	r.Body = http.MaxBytesReader(w, r.Body, DataSize)
	defer r.Body.Close()

	receivedData := make([]byte, DataSize)
	n, err = io.ReadFull(r.Body, receivedData)
	if err != nil {
		http.Error(w, "read failed", http.StatusBadRequest)
		return
	}
	if n != DataSize {
		http.Error(w, "read size failed", http.StatusBadRequest)
		return
	}

	_, err = file.Write(receivedData)
	if err != nil {
		panic(err)
	}

	w.Header().Set("Content-Type", "application/octet-stream")
	w.Header().Set("Content-Length", "1048576")
	_, err = w.Write(buffer)
	if err != nil {
		log.Printf("write failed: %v", err)
	}
	cnt += 1
	if cnt == TotalRounds {
		os.Exit(0)
	}
}

func main() {
	runtime.GOMAXPROCS(2)
	debug.SetMemoryLimit(10485760)
	var err error
	file, err = os.OpenFile("/space/file", os.O_RDWR, 0644)
	if err != nil {
		panic(err)
	}
	defer file.Close()
	http.HandleFunc(EndpointPath, exchangeHandler)

	log.Printf("Listening %s", Port)
	if err := http.ListenAndServe(Port, nil); err != nil {
		log.Fatalf("Start failed: %v", err)
	}
}
```

### flag_recovery: Flag 2

Flag 2 要复杂一些。一个核心的问题是：怎么在传输到新文件的过程中把旧文件部分区域释放出来？这可以用 fallocate(2) 完成。在 Golang 中对应的是： 其中 0x1|0x2 对应 FALLOC_FL_KEEP_SIZE | FALLOC_FL_PUNCH_HOLE。 Alice: Bob:

Documented artifact:
err = syscall.Fallocate(int(file.Fd()), 0x1|0x2, curr, DataSize)

### flag_recovery: Flag 2 (command 2)

Flag 2 要复杂一些。一个核心的问题是：怎么在传输到新文件的过程中把旧文件部分区域释放出来？这可以用 fallocate(2) 完成。在 Golang 中对应的是： 其中 0x1|0x2 对应 FALLOC_FL_KEEP_SIZE | FALLOC_FL_PUNCH_HOLE。 Alice: Bob:

```go
// server.go Alice
package main

import (
	"errors"
	"io"
	"log"
	"net/http"
	"os"
	"runtime"
	"runtime/debug"
	"syscall"
)

const (
	DataSize     = 1 << 20 // 1MB
	Port         = ":8080"
	EndpointPath = "/exchange"
	Half         = 64
)

var file *os.File
var file1 *os.File
var file2 *os.File
var counter int

func exchangeHandler(w http.ResponseWriter, r *http.Request) {
	buffer := make([]byte, DataSize)
	n, err := file.Read(buffer)
	if err != nil {
		panic(err)
	}
	if n != DataSize {
		panic(errors.New("n != DataSize"))
	}
	_, err = file.Seek(-int64(n), io.SeekCurrent)
	if err != nil {
		panic(err)
	}
	curr, err := file.Seek(0, io.SeekCurrent)
	if err != nil {
		panic(err)
	}
	err = syscall.Fallocate(int(file.Fd()), 0x1|0x2, curr, DataSize)
	if err != nil {
		panic(err)
	}
	_, err = file.Seek(int64(n), io.SeekCurrent)
	if err != nil {
		panic(err)
	}
	if r.Method != http.MethodPost {
		http.Error(w, "not allowed", http.StatusMethodNotAllowed)
		return
	}

	r.Body = http.MaxBytesReader(w, r.Body, DataSize)
	defer r.Body.Close()

	receivedData := make([]byte, DataSize)
	n, err = io.ReadFull(r.Body, receivedData)
	if err != nil {
		http.Error(w, "read failed", http.StatusBadRequest)
		return
	}
	if n != DataSize {
		http.Error(w, "read size failed", http.StatusBadRequest)
		return
	}

	if counter < Half {
		_, err = file1.Write(receivedData)
	} else {
		_, err = file2.Write(receivedData)
	}
	if err != nil {
		panic(err)
	}
	counter++

	w.Header().Set("Content-Type", "application/octet-stream")
	w.Header().Set("Content-Length", "1048576") // 1MB = 1048576 字节
	_, err = w.Write(buffer)
	if err != nil {
		log.Printf("write failed: %v", err)
	}
	if counter == Half*2 {
		os.Exit(0)
	}
}

func main() {
	runtime.GOMAXPROCS(2)
	debug.SetMemoryLimit(10485760)

	var err error
	file1, err = os.Create("/space/file1")
	if err != nil {
		panic(err)
	}
	defer file1.Close()
	file1.Truncate(DataSize * Half)
	file2, err = os.Create("/space/file2")
	if err != nil {
		panic(err)
	}
	defer file2.Close()
	file2.Truncate(DataSize * Half)

	file, err = os.OpenFile("/space/file", os.O_RDWR, 0644)
	if err != nil {
		panic(err)
	}
	defer file.Close()
	http.HandleFunc(EndpointPath, exchangeHandler)

	log.Printf("Listening %s", Port)
	if err := http.ListenAndServe(Port, nil); err != nil {
		log.Fatalf("Start failed: %v", err)
	}
}
```

### flag_recovery: Flag 2 (command 3)

Flag 2 要复杂一些。一个核心的问题是：怎么在传输到新文件的过程中把旧文件部分区域释放出来？这可以用 fallocate(2) 完成。在 Golang 中对应的是： 其中 0x1|0x2 对应 FALLOC_FL_KEEP_SIZE | FALLOC_FL_PUNCH_HOLE。 Alice: Bob:

```golang
// client.go Bob
package main

import (
	"bytes"
	"fmt"
	"io"
	"log"
	"net/http"
	"os"
	"runtime"
	"runtime/debug"
	"syscall"
	"time"
)

const (
	DataSize    = 1 << 20 // 1MB
	Half        = 32 * 2
	TotalRounds = Half * 2
	ServerURL   = "http://127.0.0.1:8080/exchange"
)

func main() {
	runtime.GOMAXPROCS(2)
	debug.SetMemoryLimit(10485760)

	client := &http.Client{}
	file1, err := os.OpenFile("/space/file1", os.O_RDWR, 0644)
	if err != nil {
		panic(err)
	}
	defer file1.Close()
	file2, err := os.OpenFile("/space/file2", os.O_RDWR, 0644)
	if err != nil {
		panic(err)
	}
	defer file2.Close()
	file, err := os.Create("/space/file")
	if err != nil {
		panic(err)
	}
	defer file.Close()
	file.Truncate(DataSize * TotalRounds)

	time.Sleep(1 * time.Second)

	buffer := make([]byte, DataSize)

	var n int
	for i := 1; i <= TotalRounds; i++ {
		if i <= Half {
			n, err = file1.Read(buffer)
		} else {
			n, err = file2.Read(buffer)
		}
		if err != nil {
			panic(err)
		}
		if n != DataSize {
			log.Fatalf("%d: read size not match", i)
		}
		if i <= Half {
			_, err = file1.Seek(-int64(n), io.SeekCurrent)
			curr, err := file1.Seek(0, io.SeekCurrent)
			if err != nil {
				panic(err)
			}
			err = syscall.Fallocate(int(file1.Fd()), 0x1|0x2, curr, DataSize)
			if err != nil {
				panic(err)
			}
			_, err = file1.Seek(int64(n), io.SeekCurrent)
			if err != nil {
				panic(err)
			}
		} else {
			_, err = file2.Seek(-int64(n), io.SeekCurrent)
			curr, err := file2.Seek(0, io.SeekCurrent)
			if err != nil {
				panic(err)
			}
			err = syscall.Fallocate(int(file2.Fd()), 0x1|0x2, curr, DataSize)
			if err != nil {
				panic(err)
			}
			_, err = file2.Seek(int64(n), io.SeekCurrent)
			if err != nil {
				panic(err)
			}
		}
		req, err := http.NewRequest("POST", ServerURL, bytes.NewReader(buffer))
		if err != nil {
			log.Fatalf("%d new request failed: %v", i, err)
		}
		req.Header.Set("Content-Type", "application/octet-stream")
		req.ContentLength = DataSize

		resp, err := client.Do(req)
		if err != nil {
			log.Fatalf("%d send failed: %v", i, err)
		}

		responseData := make([]byte, DataSize)
		n, err = io.ReadFull(resp.Body, responseData)
		resp.Body.Close()
		if err != nil {
			log.Fatalf("%d read failed: %v", i, err)
		}
		if n != DataSize {
			log.Fatalf("%d read size not match", i)
		}

		_, err = file.Write(responseData)
		if err != nil {
			panic(err)
		}

		fmt.Printf("%d succeed.\n", i)
	}

	fmt.Println("Done!")
}
```

## Source

- Repository: `USTC-Hackergame/hackergame2024-writeups`
- Path: `official/看不见的彼方：交换空间/README.md`
- Commit: `deb6fa3f906e2d0e905f5de5b12757d89f54f812`
- URL: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/official/看不见的彼方：交换空间/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
