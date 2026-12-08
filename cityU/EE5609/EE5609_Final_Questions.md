# EE5609 2026-27 Semester A Final Examination

**Duration: 120 minutes        Total Marks: 100**

Name _________________________ Student ID _________________________

*Answer all five questions. Show working and include units. Use decimal units: 1 kbps = 1,000 bit/s and 1 Mbps = 1,000,000 bit/s. Round final numerical results to at least three significant figures.*

---

## Question 1: (30 marks)

(a) A system is required to achieve an availability of 99.999%. Assuming a year of 365 days, calculate the maximum allowable downtime of this system. (6 marks)

(b) A half-duplex wired LAN uses CSMA/CD at 10 Mbps. The longest path between two stations S and D contains five cable segments of 300 m each, connected by four repeaters. Propagation takes 1 μs per 100 m of cable, and each repeater adds 2 μs in each direction. Determine the minimum whole-byte frame length needed for collision detection. Count the complete frame and ignore all other timing overhead; do not apply a standard Ethernet minimum frame size. (8 marks)

(c) Consider a 150 km point-to-point link that operates at 6 Mbps. The signal propagation speed is 2 × 10⁸ m/s. A sender transmits frames of 750 bytes each over this link using stop-and-wait flow control. The receiver sends an ACK immediately after receiving an entire frame; the ACK transmission time and all processing times are negligible. The sender always has data available. (16 marks)

(i) Calculate the one-way propagation delay and the transmission delay of one frame. (4 marks)

(ii) Calculate the utilization U of the link. (6 marks)

(iii) The sender now uses Go-Back-N with a sender window of W = 2 frames. Calculate the new utilization U of the link. (6 marks)

---

## Question 2: (20 marks)

Figure 1 shows three hub-based Ethernets connected by a router. Host A and two other hosts are attached to hub 1, three hosts are attached to hub 2, and host B and two other hosts are attached to hub 3. Hosts attached to different hubs are in different IP subnets, and the router is the default gateway of every host.

The MAC addresses are:

- A: 10:16:10:3E:10:10
- Router interface attached to hub 1: 10:16:10:3E:10:01
- B: 10:16:30:3E:10:10

```
                            Router
                       ┌───────┼───────┐
                       │       │       │
                     hub 1   hub 2   hub 3
                     / | \   / | \   / | \
                    ·  A  · ·  ·  · ·  B  ·
```

*Figure 1. Network for Question 2.*

All ARP caches are initially empty. A sends one ping request to B, and B replies. No other hosts transmit.

(a) Complete the table in chronological order with the frames as seen at A. For each frame, give its source MAC address, destination MAC address, and purpose. (12 marks)

| Frame | Source MAC address | Destination MAC address | Purpose |
|:--:|:--:|:--:|:--:|
| 1 |  |  |  |
| 2 |  |  |  |
| 3 |  |  |  |
| 4 |  |  |  |

(b) In IEEE 802.11 wireless LANs, explain the terms basic service set (BSS) and extended service set (ESS). Does an ad hoc WLAN need an access point? Justify your answer. (8 marks)

---

## Question 3: (20 marks)

Figure 2 shows a network of six routers. Links are bidirectional, with the same cost in both directions.

```
        u ──── 4 ──── v ──── 6 ──── w
        │           │            │
        1           3            3
        │           │            │
        x ──── 2 ──── y ──── 2 ──── z
```

*Figure 2. Network and link costs for Question 3.*

(a) Run Dijkstra's algorithm from u and complete the table. N′ contains the nodes whose least-cost paths are known. D(a) is the current cost estimate from u to a, and p(a) is its predecessor. Initialization is supplied. (8 marks)

| Step | N′ | D(v), p(v) | D(w), p(w) | D(x), p(x) | D(y), p(y) | D(z), p(z) |
|:--:|:--:|:--:|:--:|:--:|:--:|:--:|
| 0 | u | 4, u | ∞ | 1, u | ∞ | ∞ |
| 1 |  |  |  |  |  |  |
| 2 |  |  |  |  |  |  |
| 3 |  |  |  |  |  |  |
| 4 |  |  |  |  |  |  |
| 5 |  |  |  |  |  |  |

(b) Draw the least-cost-path tree rooted at u, with link costs. (5 marks)

(c) Distinguish forwarding from routing. Which of the two jobs does Dijkstra's algorithm perform? Justify your answer. (7 marks)

---

## Question 4: (15 marks)

(a) A UDP client on a host with IP address 198.30.6.10 sends a request from source port 53000 to a server with IP address 196.10.0.50 at port 1200. The server sends one UDP reply back to the client. State the source IP address, source port number, destination IP address, and destination port number of the reply. (6 marks)

(b) Compare TCP with UDP with respect to each of the following three aspects: (i) reliable delivery; (ii) delivery order; (iii) connection establishment. Briefly describe how the two protocols differ in each aspect. (9 marks)

---

## Question 5: (15 marks)

Computer H connects to the Internet through a home broadband gateway M (a combined modem and home router). H has the following network settings. M's LAN address is 192.168.20.1 and its public Internet-facing address is 203.0.113.6.

| Setting | Value |
|---|---|
| DHCP enabled | Yes |
| IPv4 address | 192.168.20.30 |
| Subnet mask | 255.255.255.0 |
| Default gateway | 192.168.20.1 |
| DHCP server | 192.168.20.1 |
| DNS server | 192.168.20.1 |

(a) M performs four major tasks in this home network. Identify the four tasks and briefly describe the purpose of each. (6 marks)

(b) H requests the Web page at http://www.example.net. All caches on H are initially empty. The Web server's IP address is 198.51.100.80. Complete the table in chronological order up to the first frame carrying the Web page. Give each frame's purpose and its source and destination IP addresses as seen at H. Include only application-layer requests and replies. Omit ARP and TCP connection-establishment frames. (9 marks)

| Frame | Source IP address | Destination IP address | Purpose of frame |
|:--:|:--:|:--:|:--:|
| 1 |  |  |  |
| 2 |  |  |  |
| 3 |  |  |  |
| 4 |  |  |  |

End of examination paper

---

## Reconstruction Notes（非试卷内容 · 存档说明）

> 本文件由考后回忆稿 `26final_test.md`（2026-12-08 期末）重构，卷面语言与版式仿 mid1/mid2 真题卷。**回忆原值**＝照抄自回忆稿；**补齐值**＝回忆缺失、按期中卷惯例与课程材料补齐，不保证与真题一致。

### 卷头（全部为补齐值）

- 考试时长 120 minutes、Total Marks: 100、各题与小问分值均未出现在回忆稿中。分值分配仿期中卷风格：Q1 30（a 6 / b 8 / c 16）、Q2 20（a 12 / b 8）、Q3 20（a 8 / b 5 / c 7）、Q4 15（a 6 / b 9）、Q5 15（a 6 / b 9），合计 100。
- 标题、Name/Student ID 行与 instructions 行（"Answer all five questions…"）沿用 mid1 卷头原句；卷尾 "End of examination paper" 沿用 mid2 卷尾原句。

### Question 1

- (a) 99.999%、365 天：**回忆原值**。
- (b) 5 段×300 m、1 μs per 100 m、4 repeaters×2 μs each direction、站点名 S/D、以 bytes 计最小帧长：**回忆原值**；**链路速率 10 Mbps 为补齐值**（回忆缺失；mid1 Q3(a) 同型题用 25 Mbps）。措辞整体仿 mid1 Q3(a) 原句，含 "do not apply a standard Ethernet minimum frame size"。
- (c) 150 km、6 Mbps、750-byte frame、stop-and-wait、GBN W=2：**回忆原值**；**传播速度 2 × 10⁸ m/s 为补齐值**（课程标准假设）；"receiver sends an ACK immediately…negligible / sender always has data available" 两句仿 mid1 Q2 场景补入。

### Question 2

- (a) 拓扑（router 连 3 个 hub、A 在 hub 1、B 在 hub 3、每 hub 三台主机）与三个 MAC 地址：**回忆原值**。**触发场景 "A pings B, B replies" 为补齐值**（仿 mid2 Q1 场景；回忆只记了 all cache 空）。回忆原话"以A的视角，写从A发出去的帧"在卷面写成 "frames as seen at A"——回忆中的 4 行空表只有按 A 所在网段上出现的 4 个帧（ARP request / ARP reply / ping request / ping reply）才能闭合，**这是全卷最大的一处推断**。B 的 MAC 在 A 网段的帧中不出现，推测真题将其给出作干扰项。"Hosts on different hubs are in different IP subnets / router is the default gateway" 两句为补齐值（跨子网 ARP 的前提）。
- (b) BSS、ESS、ad hoc WLAN 是否需要 AP：**回忆原值**。

### Question 3

- (a) 回忆只有 "Dijkstra" 一词：**网络图全部为补齐值**——6 节点 u, v, w, x, y, z；边权 u–v 4、u–x 1、v–w 6、v–y 3、w–z 3、x–y 2、y–z 2。表格版式（N′ 列、D(·), p(·) 列、Step 0 初始化行、5 步空行）仿 mid2 Q2(a)。
- (b) 回忆只有 "least-cost" 一词：**按 mid2 Q2(b) 原句式补全**（least-cost-path tree rooted at u）。
- (c) forwarding vs routing、Dijkstra 做哪个 job：**回忆原值**，按卷面语气补全。

### Question 4

- (a) 198.30.6.10:53000 → 196.10.0.50:1200、求 server 回复四元组：**回忆原值**。
- (b) reliable delivery / delivery order / connection establishment 三点：**回忆原值**。

### Question 5

- (a) "光猫 M 有 4 个任务、分别说出职责"：**回忆原值**；场景段与设置表为**补齐值**——数值沿用 mid2 Q4 惯用段（H=192.168.20.30、M LAN 口=192.168.20.1、公网=203.0.113.6、DHCP/DNS/gateway 均为 M）；设备表述取 "home broadband gateway M (a combined modem and home router)" 以兼容回忆中的"光猫"。本小问疑似 mid2 Q4(a)（"identify the roles performed by R"）的变体。
- (b) "H 问 DNS" 与 4 行表（Frame / Source IP / Destination IP / Purpose 列序）：**回忆原值**；其余按 mid2 Q4(b) 原句补全：example.net、服务器 198.51.100.80、"as seen at H"、"up to the first frame carrying the Web page"、"Omit ARP and TCP connection-establishment frames"。

---

*最后更新：2026-12-09 · 依据：`26final_test.md`（回忆稿）+ mid1/mid2《Questions & Solutions》卷面风格 · 作者：60209978 Zhuang Zhanquan（AI 协助重构）*
