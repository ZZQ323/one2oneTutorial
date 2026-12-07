# CS5285 期末 Cheatsheet（一页正反 · 打印版）

> 打印建议：A4 双面、双栏、6-7pt 字号。正面=密码学与认证协议；反面=密钥管理/计算机安全/网络安全。

---

## 【正面】

### A. 服务-威胁-机制

| Service | Threat | Mechanism |
|---|---|---|
| Confidentiality 保密 | data disclosure | encryption |
| Integrity 完整 | data alteration | MAC / digital signature |
| Availability 可用 | DoS | redundancy |
| Entity Authn | masquerade | authentication protocol |
| Origin Authn | forgery | MAC / signature |
| Non-repudiation 不可否认 | repudiation | digital signature（唯一） |
| Access Control | illegitimate access | access control model |

### B. 常数速查

- **DES**: key 56, block 64, subkey 48/轮, S-box 8 个；**3DES**(K1,K2,K1) 有效 112-bit；**DESX**: C = K3⊕DES(K2, M⊕K1)，总空间=|K1|+|K2|+|K3|
- **AES**: block 128, key 128/192/256, rounds 10/12/14
- 暴力破解 n-bit key：平均 2^(n-1) 次；实践模长 RSA n / ElGamal p ≥ 1024-bit（现代 2048+）
- 底层难题：**RSA = integer factorization；ElGamal = DLP；DH = CDH（与 DLP 相关但不同）**。解 DLP ⇒ 恢复 x ⇒ 解一切 ElGamal 密文

### C. 分组模式（方程 & 解密）

| 模式 | 加密 | 解密 |
|---|---|---|
| ECB | Cᵢ=E(K,Pᵢ) | Pᵢ=D(K,Cᵢ) |
| CBC | Cᵢ=E(K, Cᵢ₋₁⊕Pᵢ), C₀=IV | Pᵢ=Cᵢ₋₁⊕D(K,Cᵢ) |
| CTR | Cᵢ=Pᵢ⊕E(K, IV+i) | Pᵢ=Cᵢ⊕E(K, IV+i)（**只需 E，单向函数即可**） |

- **错误传播**：CBC 密文 1-bit 错→当前块全乱+下块对应位翻；CTR 1-bit 错→仅对应位翻。CBC 丢块→丢 1 块+下 1 块乱；CTR 丢块→计数器失步**后续全乱**
- **块操作计数（高频！）**：解密第 n 块：CBC 只需 C(n-1),Cn；CTR 只需 Cn。**改**第 n 块明文：CBC 从 n 到末尾全重加密；CTR 只 1 块。**插**块到 n 后：链接/计数器后移→新块+其后全部重做；文件**只存密文**→须先解密再重加密（2020 Mode3 改第 51 块=49 解密+50 重加密=99 次）
- **模式选择**：做 MAC→CBC（CBC-MAC）；磁盘任意块更新→CTR；单块短数据（80-bit key 低带宽）→ECB（无 IV 开销）；只有单向函数 f(k,m)→CTR 型（加解密均不需 D）。ECB 缺点：同明文块同密文（模式泄漏）+可删改块不察觉；CTR 优点：并行/随机访问
- **自定义模式三步**：写解密方程→推错误传播→找弱点（如 Ci⊕C(i-1)=E(K,Pi) 裸露单块值=同 ECB 泄漏）

### D. 公钥

- **RSA**：n=pq, φ=(p-1)(q-1), ed≡1 mod φ；C=M^e, M=C^d；签名 S=M^d，验证 M=S^e。**e=3 且 n≡2(mod 3)**→p,q≡{1,2}→φ≡0(mod 3)→**d 不存在**。**Fixed points** M^e≡M(mod n)⟺M≡0,±1 (mod p 和 mod q) 至多 9 个。**签名碰撞**：S 只看 M mod n→M±k·n 同签名（m=99,n=77→22 或 176）
- **ElGamal**：y=g^x；C=(A,B)=(g^r, M·y^r)；解密：**先逐次幂求 x=log_g(y)，K=A^x，M=B·K⁻¹ mod p**（小 p 用 2020 例：p=19,g=3,y=14→x=13, K=2¹³=3, M=14·3⁻¹=14·13=11）
- **DH**：A=g^a, B=g^b, K=g^ab；MITM：Trudy 中转 g^t 两头各建密钥；防：签名/AH。**PFS=密钥不被长期私钥泄露暴露→DH 型 agreement 有 PFS，transport 无**
- 模逆速算：负数先化正（-97 mod 13=7），再 7×2=14≡1→7⁻¹=2；|Z_n*|=φ(n)，Z₁₅*={1,2,4,7,8,11,13,14} 8 个

### E. Hash / MAC / 签名

- Hash 三性质：one-way（preimage 难）、2nd-preimage（weak CR）、collision（strong CR）。CR⇒one-way
- **复杂度**：找原像 2^n；**找碰撞 2^(n/2)**（生日界）；MAC 只看 tag 长 t：给定 MAC(z) 找碰撞 2^(t/2)（**与 key 长无关**）。速查：100bit→2⁵⁰；128/MD5→2⁶⁴；SHA-1→2⁸⁰；SHA(MD5‖MD5‖MD5)=384bit→2¹⁹²
- **H(x)=g^x mod p 不抗碰撞**：费马小定理 g^(x+p-1)=g^x→取 x, x+p-1（3^x mod 23 取 x,y>100）
- CBC-MAC：T=最后一块密文；**伪造**：知 (M0‖M1,T') 与 (M2‖M3‖M4,T'')→M'''=M0‖M1‖X‖M3‖M4，X=M2⊕T'
- 对比：hash 无密钥任何人可算；MAC 双方共享密钥→**无不可否认**；签名私钥唯一→**唯一给 non-repudiation**。HMAC(SHA-1) 输出=160bit
- **组合方案缺陷判断**：H(E(K,M))→改密文重算 H 即过→无认证；E(K,H(M))→没传 M→无法恢复；正确：**E(K,M‖H(M)) 或 E(K,M)‖MAC(K,M)**

### F. 认证协议（8/9 卷必考）

- **Entity Auth = Freshness + Data Origin Auth**。freshness 来源：nonce（提供方负责不重复）/timestamp（需时钟同步+window of acceptance+log）/counter（防 preplay 要不可预测）
- 分析协议五问：**谁认证谁？freshness 哪来？origin auth 靠什么（MAC/签名/带冗余加密）？key control 谁有？explicit key auth（协议里用没用新 K）？**
- **对称 C-R 四法**（Bob 验 Alice，基准 H(K,N)）：①回 E(K,N) ②回 MAC(K,N) ③B 发 E(K,N')→A 解密回 N'（验解密能力）④加身份标识防反射：E(K,N‖B)/MAC(K,N‖B)
- **公钥 C-R**：B→A:{R}Alice，A 解密回 R；或 B→A:R，A 回 [R]Alice
- **反射攻击**：把 verifier 自己的挑战弹回去让它算出 MAC 再回赠冒充；防=消息含目标标识符 B；签名天然免疫
- **修复题模板**（2020Q3b）：{RA+1,RB}Apublic 任何人都能加密→B 没认证 A；末条改 **[RB]Alice 签名**或引入密钥派生
- 三攻击：masquerade（无 origin auth）/replay（无 freshness）/reflection（无方向标识）
- 密钥术语：**transport=一方选 K（有 key control）；agreement=DH 双方贡献；confirmation=证明对方拿到 K**；implicit=可能拿到（未用）；explicit=协议内已用 K

## 【反面】

### G. 密钥管理与 PKI

- n 人直连：每人 n-1 把长密钥；**KDC**（生成+分发，中心有 key control）/KTC（转发 A 的密钥，key forwarding 时只与一方通信）→每人只存 1 把
- 密钥层级：master key（极少用）→密钥加密密钥→session key（常用）；上层须强于下层
- Needham-Schroeder/Kerberos：S 生成 Kab 分别用 Kas/Kbs 加密下发；S→A 有认证（NA+KAS），A→B 靠用 Kab 的回执
- **证书 CertA=(IDA, PKA, expiry, CA 名, SignCA(...))**。验证：CA 公钥验签→有效期→**证书链上行到受信 root（cross-certify 或自签）**→撤销状态。**验签只绑定 ID↔key，不证明出示者本人**
- **撤销**：CRL=CA 签名的序列号列表，**定期发布**（否则不知是否最新）；OCSP=在线实时但 CA 成瓶颈
- 信任模型：**Monopoly**（单 CA，被攻破全完）/ **Anarchy=PGP**（信任不可传递）/ **Structured**（浏览器内置多 root，现行）
- **PGP 合法性**：权重 trusted=1/X，usually-trusted=1/Y，**总和≥1 即合法**（X=3,Y=5：2 trusted+2 usually=16/15≥1 ✓）

### H. 计算机安全

- **密码文件 (y,s) 八法判断**（0910/1314 两考原题）：**安全={H(pwd,s), E(pwd,s), MAC(s,pwd), MAC(pwd,s)}**（验证依赖 s，须逐 salt 重算）；**不安全={H(s)⊕pwd, H(s)⊕H(pwd), E(s,pwd), E(s,H(pwd))}**（s 作 key/pad 可直接逆出 pwd，或预计算 H(p) 通用）
- 密码计算：62^8≈2.18×10¹⁴，平均一半≈1260 天@10⁶/s；逐字符反馈→平均 62/2×8=248 次；**salt 公开**：每用户字典 62^8；**salt 保密**：×2^8 种 salt
- **2FA**：know/have/are 中取 2（ATM=卡+PIN；密码+SMS OTP）。复制 QR 案例暴露="have"被复制失效→须绑 biometric 或位置
- **OTP 令牌**：挑战型 H(R,K)（K 在令牌+服务器，输 PIN 解锁）；时间型 TOTP=H(T,K)，T=unix/30s，需同步；一次性→钓走只亏一次
- **phishing**：伪装可信实体→仿冒站收凭据；防钓鱼登录=一次性凭据（OTP/挑战-响应）+验证服务器身份+教育
- **malware 判断**：复制？→网络传播=**worm**/感染文件=**virus**/纯复制耗资源=**bacteria**；不复制→条件触发破坏=**logic bomb**/伪装藏功能=**trojan**/秘密入口=**trapdoor**
- **防火墙**：packet filter（网络层，五元组+flags，快，无状态）／stateful（传输层记连接，防 ACK scan）／application proxy（应用层全视图，慢，**重建新包**→防火墙后主机被隐藏+Firewalk 失效）／personal（单机）
- **ACL 样例**（只许内部访问外部 SSL）：`allow in→out any:443 TCP`；`allow out:443→in >1023 TCP ACK`；`deny all`（末行永远 deny all；ACK=只放回程包）
- **TCP ACK scan**：无握手发 ACK→packet filter 放行→RST=开端口；stateful 查连接表防。**Firewalk：TTL=到防火墙跳数+1**；放行端口→time exceeded 回包；proxy 重置 TTL→失效。共同目的=探测防火墙后开放端口

### I. SSL/TLS 与 IPSec

- SSL 在 **socket 层**（HTTP 与 TCP 之间）；服务：**服务器单向认证+机密性**+记录层 MAC 完整性。握手：RA→CertB,RB→{S}Bob→双方 Finished=PRF(K,h(msgs))，**K=h(S,RA,RB)**；session（公钥，贵）vs connection 复用（只对称）
- **SSL 无法匿名**：CertB 明文→身份暴露；改法借 IPSec 公钥 main mode：先匿名 DH，再用新 K 加密传身份。**DoS 视角**：删 client nonce→server 先做昂贵公钥运算才能验→更易 DoS
- **IKE Phase1 六变体**={签名, 公钥加密, 对称密钥}×{main, aggressive}，都基于 DH，机制只定 proof 算法。**main 藏身份**（对称 main 除外：算 K 需 KAB→ID=IP）；**aggressive 露身份**（公钥 aggressive 除外=唯一藏）；**plausible deniability=公钥加密型**（proof 是 MAC 非签名）；main 可协商 g,p
- **IPSec**：transport（host↔host，原 IP 头保留可见）vs tunnel（GW↔GW / host↔GW 远程接入：原整包当数据+**新外头**，原头隐藏）。**AH**=仅认证，覆盖不可变头字段；**ESP**=机密+可选认证，不保护外头
- **选择口诀**：认证含 IP 头、无机密→**AH+transport**；机密+认证不含头→**ESP+tunnel**
- **tunnel 地址**：outer=两端 SGW 接口地址；inner=原主机地址不变

### J. 无线与 DoS

- **GSM**：Ki(128bit) 只在 **SIM+AuC**。AuC 发 triplet(RAND, XRES, Kc) 给 BS；MS：SRES=A3(RAND,Ki)、Kc=A8(RAND,Ki)；空口 A5(Kc) 流加密；匿名用 TMSI。**SRES 32bit→猜中 2⁻³²；RAND 128bit 防重复**。缺陷：**BS 不受认证（假基站）**、加密不自动、无完整性
- **GSM↔3GPP 共同目标**：用户认证+空口机密+身份匿名。**3GPP 改进**：互认证（MS 验 AUTN=SQN⊕AK‖AMF‖MAC：验 MAC 防假基站、验 SQN 防重放）；CK+IK 各 128bit（补完整性）；f1-f5 基于 AES；加密延伸到基站控制器
- 改 GSM 成相互认证：BS 向 MS 出示 **Kc 派生值**（如 h(Kc) 64bit）证明网络持有 Kc
- **WEP**：RC4+静态 key(40/104bit)+**CRC-32**（线性可伪造，有效密钥 40bit）。IV 24bit 重复→同密钥流：**M''=C''⊕C'⊕M'**。WPA=TKIP 动态 key 仍 RC4；WPA2=AES-CCMP（计数+CBC-MAC）
- **DoS**=阻止授权用户用资源→打 **availability**。手段：带宽（ping flood/smurf 广播放大）/状态（SYN）/解析放大。**DDoS=master+agents（botnet，C&C: IRC/HTTP/P2P；Mirai=IoT）多源协同**，区别=分布式多源难溯源

### K. 考场速答模板

- "给 4 种对称 C-R"→E(K,N)/MAC(K,N)/解密回发/加标识符变体（各写消息流 2 行）
- "IPSec 怎么选"→先答协议（AH 只认证 / ESP 机密+认证）再答模式（含头/端到端→transport；隐藏内网/GW→tunnel）
- "复杂度多少"→一律 2 的幂：原像 2^n、碰撞 2^(n/2)、MAC 2^(t/2)，写一句生日界理由
- "协议哪里有问题"→按 masquerade/replay/reflection 三类逐个排查，答 freshness+origin auth 缺哪个
- "为什么 X 不安全"→一句话给攻击构造（具体 XOR/伪造步骤），再一句话给修复

---
*最后更新：2026-12-08；依据 final/ 九份真题 + L6-L9 课件；对应 exam_points.jsonl P42-P83*
