# 对比

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4AF2F5CFF66D3B48`
> Repository: quanyeyang/pwd-writeup
> Original path: Dpdk-lab/multi_thread/perfomance.md
> Source: https://github.com/quanyeyang/pwd-writeup/blob/ecbe54719bc67248bcae2afb1a5a687df58b5788/Dpdk-lab/multi_thread/perfomance.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

简单测试连通性,和是否被加密了. 尝试在另一边监测收到的frame: 以字符串的形式显示: 比如我们之前发送了一个frame,tcpdump veth1的接口查看: 到这里还没有加密等等操作,我们才解决了发包控制的问题,可以控制长度和数量并且不会死循环.

## Concept

简单测试连通性,和是否被加密了. 尝试在另一边监测收到的frame: 以字符串的形式显示: 比如我们之前发送了一个frame,tcpdump veth1的接口查看: 到这里还没有加密等等操作,我们才解决了发包控制的问题,可以控制长度和数量并且不会死循环.

## Objective

Reproduce the documented solution for 对比 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 虚拟网卡
- 虚拟网卡 (command 2)
- 怎么控制frame
- 怎么控制frame (command 2)

## Tools

file, tcpdump

## Phases

### analysis: 虚拟网卡

先创建虚拟网卡: 熟悉可用的参数: 选取一些参数运行程序:

```bash
# 创建一对 veth设备，命名为 veth0 和 veth1
sudo ip link add veth0 type veth peer name veth1

# 配置IP地址（可选，用于辅助测试）
sudo ip addr add {target_ip}/24 dev veth0
sudo ip addr add {target_ip}/24 dev veth1

# 启动设备
sudo ip link set veth0 up
sudo ip link set veth1 up

# 查看设备状态及MAC地址
ip link show veth0
ip link show veth1
```

**Expected:** .//examples/dpdk-l2fwd [EAL options] -- -p PORTMASK
                               [-P]
                               [-q NQ]
                               --[no-]mac-updating
                               [--portmap="(port, port)[,(port, port)]"]

### analysis: 虚拟网卡 (command 2)

先创建虚拟网卡: 熟悉可用的参数: 选取一些参数运行程序:

```bash
sudo ./l2fwd -l 0-1 -n 4 --vdev=net_pcap0,iface=veth0 --vdev=net_pcap1,iface=veth1 -- -p 0x3 --no-mac-updating
```

**Expected:** .//examples/dpdk-l2fwd [EAL options] -- -p PORTMASK
                               [-P]
                               [-q NQ]
                               --[no-]mac-updating
                               [--portmap="(port, port)[,(port, port)]"]

### analysis: 怎么控制frame

简单测试连通性,和是否被加密了. 尝试在另一边监测收到的frame: 以字符串的形式显示: 比如我们之前发送了一个frame,tcpdump veth1的接口查看: 到这里还没有加密等等操作,我们才解决了发包控制的问题,可以控制长度和数量并且不会死循环.

```py
from scapy.all import sendpfast, Ether
pkt = Ether(dst="02:00:00:00:00:02")/b'A'*128
sendpfast([pkt]*1000, iface="veth0", pps=10000)   # 每秒 10000 pkt
```

### analysis: 怎么控制frame (command 2)

简单测试连通性,和是否被加密了. 尝试在另一边监测收到的frame: 以字符串的形式显示: 比如我们之前发送了一个frame,tcpdump veth1的接口查看: 到这里还没有加密等等操作,我们才解决了发包控制的问题,可以控制长度和数量并且不会死循环.

```bash
sudo tcpdump -i veth1 -e -n -xx       # -e 显示以太头，-xx 显示原始内容
```

### analysis: 怎么控制frame (command 3)

简单测试连通性,和是否被加密了. 尝试在另一边监测收到的frame: 以字符串的形式显示: 比如我们之前发送了一个frame,tcpdump veth1的接口查看: 到这里还没有加密等等操作,我们才解决了发包控制的问题,可以控制长度和数量并且不会死循环.

```bash
sudo tcpdump -i veth1 -A
```

### analysis: testpmd做测试

加入简单的加密逻辑, 先运行这个命令行程序:

```bash
sudo ./build/app/dpdk-testpmd -l 0-3 -n 4 -- -i \
  --forward-mode=macswap \
  --port-topology=chained \
  --burst=32
```

### analysis: 单线程处理

我们先不关心具体的加解密的逻辑,先考虑实现一个lcore处理两个端口上的收发和加解密,先用位运算模拟一下. 先调整一下参数,让一个lcore可以处理多个port上的收发问题,并且进行加密和解密. 只要再加上真实的加密逻辑,我们就可以认为这样的一个线程处理了两个端口上的收包,发包和加密,解密的过程. 两个lcore处理两个端口: A.时间的计算是否合理,为什么这里用一个线程比两个线程有时候更快? 1.采取更多数量的包实验. 2.dpdk库里面有没有更好的工具? B.好像只给第一个包进行了模拟加密,原因? 我用数据包私有内存来判断,它直接被free,但是数据残留,所以,这两个问题是一起解决的.都进行"加解密" 暂时利用发送后更改etherType,收到后验证etherType解决了这个问题,OK 具体加解密流程复杂,怎么实现? C.单线程实现之后,怎么分离线程工作的逻辑,单独拿一部分来收发,另一部分加解密工作,命令行参数是怎样的? 现在还没有放入真实的加密逻辑,先对比一下一个线程处理两个端口和两个线程分别处理两个端口的情况. 1000个包作为基准,双lcore: 一个lcore: 并没有明

```bash
sudo ./build/multi_thread/l2fwd/l2fwd -l 0 -n 4 --vdev=net_pcap0,iface=veth0 --vdev=net_pcap1,iface=veth1 -- -p 0x3 -q 2
```

### analysis: 单线程处理 (command 2)

我们先不关心具体的加解密的逻辑,先考虑实现一个lcore处理两个端口上的收发和加解密,先用位运算模拟一下. 先调整一下参数,让一个lcore可以处理多个port上的收发问题,并且进行加密和解密. 只要再加上真实的加密逻辑,我们就可以认为这样的一个线程处理了两个端口上的收包,发包和加密,解密的过程. 两个lcore处理两个端口: A.时间的计算是否合理,为什么这里用一个线程比两个线程有时候更快? 1.采取更多数量的包实验. 2.dpdk库里面有没有更好的工具? B.好像只给第一个包进行了模拟加密,原因? 我用数据包私有内存来判断,它直接被free,但是数据残留,所以,这两个问题是一起解决的.都进行"加解密" 暂时利用发送后更改etherType,收到后验证etherType解决了这个问题,OK 具体加解密流程复杂,怎么实现? C.单线程实现之后,怎么分离线程工作的逻辑,单独拿一部分来收发,另一部分加解密工作,命令行参数是怎样的? 现在还没有放入真实的加密逻辑,先对比一下一个线程处理两个端口和两个线程分别处理两个端口的情况. 1000个包作为基准,双lcore: 一个lcore: 并没有明

```bash
sudo ./build/multi_thread/l2fwd/l2fwd -l 0-1 -n 4 --vdev=net_pcap0,iface=veth0 --vdev=net_pcap1,iface=veth1 -- -p 0x3
```

### analysis: 单线程处理 (command 3)

我们先不关心具体的加解密的逻辑,先考虑实现一个lcore处理两个端口上的收发和加解密,先用位运算模拟一下. 先调整一下参数,让一个lcore可以处理多个port上的收发问题,并且进行加密和解密. 只要再加上真实的加密逻辑,我们就可以认为这样的一个线程处理了两个端口上的收包,发包和加密,解密的过程. 两个lcore处理两个端口: A.时间的计算是否合理,为什么这里用一个线程比两个线程有时候更快? 1.采取更多数量的包实验. 2.dpdk库里面有没有更好的工具? B.好像只给第一个包进行了模拟加密,原因? 我用数据包私有内存来判断,它直接被free,但是数据残留,所以,这两个问题是一起解决的.都进行"加解密" 暂时利用发送后更改etherType,收到后验证etherType解决了这个问题,OK 具体加解密流程复杂,怎么实现? C.单线程实现之后,怎么分离线程工作的逻辑,单独拿一部分来收发,另一部分加解密工作,命令行参数是怎样的? 现在还没有放入真实的加密逻辑,先对比一下一个线程处理两个端口和两个线程分别处理两个端口的情况. 1000个包作为基准,双lcore: 一个lcore: 并没有明

```bash
Forwarded 1000 frames in 19.51784 seconds
The speed is 51.23518 frame/s...
```

### analysis: 测试

用dpdk-testpmd来做产生流量进行测试.我们对于一个网口进行流量发送,然后查看效果. 然后进行单向发送的配置: 这样的配置应该没有问题: 以5000000个数据包做基准,虽然我不知道会不会有性能的限制. 因为之前并没有做过性能测试相关的工作,所以肯定有很多不严谨和不对的地方,仅从实验结果的数据来看,加速比是随着frame大小的上升而降低的. 原因是什么? 猜测:I/O和加解密的工作肯定都会变多,但是I/O带来的开销更大,导致I/O和加解密解耦的工作方式的效率下降. 但是我这里的多线程并不明显,因为只有两个线程,一个来负责收发,一个负责加解密.

```bash
sudo dpdk-testpmd -l 2-3 -n 4 \
       --vdev=net_pcap0,iface=veth0 \
       --file-prefix=testpmd \
       --proc-type=auto \
       -- --forward-mode=txonly \
       --txd=1024 --rxd=1024 \
       --port-topology=loop \
       --nb-ports=1 \
       -i
```

### analysis: 测试 (command 2)

用dpdk-testpmd来做产生流量进行测试.我们对于一个网口进行流量发送,然后查看效果. 然后进行单向发送的配置: 这样的配置应该没有问题: 以5000000个数据包做基准,虽然我不知道会不会有性能的限制. 因为之前并没有做过性能测试相关的工作,所以肯定有很多不严谨和不对的地方,仅从实验结果的数据来看,加速比是随着frame大小的上升而降低的. 原因是什么? 猜测:I/O和加解密的工作肯定都会变多,但是I/O带来的开销更大,导致I/O和加解密解耦的工作方式的效率下降. 但是我这里的多线程并不明显,因为只有两个线程,一个来负责收发,一个负责加解密.

```bash
testpmd> stop
   testpmd> port stop all
   testpmd> port config all txq 1
   testpmd> port config all rxq 1
   testpmd> set fwd txonly
   testpmd> set txpkts 64
   testpmd> port start all
   testpmd> show config fwd    # 确认配置
   testpmd> start tx_first
```

### analysis: 测试 (command 3)

用dpdk-testpmd来做产生流量进行测试.我们对于一个网口进行流量发送,然后查看效果. 然后进行单向发送的配置: 这样的配置应该没有问题: 以5000000个数据包做基准,虽然我不知道会不会有性能的限制. 因为之前并没有做过性能测试相关的工作,所以肯定有很多不严谨和不对的地方,仅从实验结果的数据来看,加速比是随着frame大小的上升而降低的. 原因是什么? 猜测:I/O和加解密的工作肯定都会变多,但是I/O带来的开销更大,导致I/O和加解密解耦的工作方式的效率下降. 但是我这里的多线程并不明显,因为只有两个线程,一个来负责收发,一个负责加解密.

```bash
txonly packet forwarding - ports=1 - cores=1 - streams=1 - NUMA support enabled, MP allocation mode: native
 Logical Core 3 (socket 0) forwards packets on 1 streams:
   RX P=0/Q=0 (socket 0) -> TX P=0/Q=0 (socket 0) peer=02:00:00:00:00:00
```

## Source

- Repository: `quanyeyang/pwd-writeup`
- Path: `Dpdk-lab/multi_thread/perfomance.md`
- Commit: `ecbe54719bc67248bcae2afb1a5a687df58b5788`
- URL: https://github.com/quanyeyang/pwd-writeup/blob/ecbe54719bc67248bcae2afb1a5a687df58b5788/Dpdk-lab/multi_thread/perfomance.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
