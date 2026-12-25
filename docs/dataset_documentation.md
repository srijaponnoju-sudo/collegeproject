# Dataset Documentation

All three datasets were taken from Kaggle copies, not the official downloads. Format: CSV.
No official per-feature dictionary was verified. Feature meanings below follow the column names.
Class counts are in reports/results/ and graphs are in reports/graphs/.

## 1. NF-ToN-IoT-v2
- Official page: https://staff.itee.uq.edu.au/marius/NIDS_datasets/
- Copy used: shahidabbas76/nf-ton-iot-v2-full-dataset (counts match official)
- Licence: academic research use with citation; commercial use needs the authors' agreement
- Collection: NetFlow features made from the ToN-IoT IoT testbed packet captures
- Size: 16,940,496 rows; 2,477,944 unique without IP addresses and ports
- Missing: none. Duplicates: 85% once IP addresses and ports are removed
- Labels: Label (0 benign, 1 attack), Attack (Benign, scanning, xss, ddos, password,
  dos, injection, backdoor, mitm, ransomware)
- Limitations: no timestamps; very few unique backdoor and ransomware rows; huge values
  in the two SECOND_BYTES columns

Features
- Identifiers (removed): IPV4_SRC_ADDR, L4_SRC_PORT, IPV4_DST_ADDR, L4_DST_PORT
- Protocol: PROTOCOL, L7_PROTO
- Volume: IN_BYTES, IN_PKTS, OUT_BYTES, OUT_PKTS
- TCP: TCP_FLAGS, CLIENT_TCP_FLAGS, SERVER_TCP_FLAGS, TCP_WIN_MAX_IN, TCP_WIN_MAX_OUT
- Time: FLOW_DURATION_MILLISECONDS, DURATION_IN, DURATION_OUT
- TTL and packet length: MIN_TTL, MAX_TTL, LONGEST_FLOW_PKT, SHORTEST_FLOW_PKT,
  MIN_IP_PKT_LEN, MAX_IP_PKT_LEN
- Rate: SRC_TO_DST_SECOND_BYTES, DST_TO_SRC_SECOND_BYTES, SRC_TO_DST_AVG_THROUGHPUT,
  DST_TO_SRC_AVG_THROUGHPUT
- Retransmission: RETRANSMITTED_IN_BYTES, RETRANSMITTED_IN_PKTS,
  RETRANSMITTED_OUT_BYTES, RETRANSMITTED_OUT_PKTS
- Packet size bins: NUM_PKTS_UP_TO_128_BYTES, NUM_PKTS_128_TO_256_BYTES,
  NUM_PKTS_256_TO_512_BYTES, NUM_PKTS_512_TO_1024_BYTES, NUM_PKTS_1024_TO_1514_BYTES
- Application: ICMP_TYPE, ICMP_IPV4_TYPE, DNS_QUERY_ID, DNS_QUERY_TYPE,
  DNS_TTL_ANSWER, FTP_COMMAND_RET_CODE

## 2. CICIoT2023
- Official page: https://www.unb.ca/cic/datasets/iotdataset-2023.html
- Copy used: madhavmalhotra/unb-cic-iot-dataset (169 files)
- Licence: redistribution allowed with citation of the dataset and paper
- Collection: 33 attacks on a network of 105 IoT devices
- Size: 46,686,579 rows; 34 duplicates
- Missing: none
- Labels: BenignTraffic and 33 attacks in the DDoS, DoS, Recon, Web-based, brute force,
  spoofing and Mirai groups
- Limitations: strong class imbalance; 12 near-constant features; the split uses a sample

Features (46)
- Time and rate: flow_duration, Duration, Rate, Srate, Drate, IAT
- Header and protocol: Header_Length, Protocol Type
- TCP flags: fin_flag_number, syn_flag_number, rst_flag_number, psh_flag_number,
  ack_flag_number, ece_flag_number, cwr_flag_number, ack_count, syn_count, fin_count,
  urg_count, rst_count
- Protocol indicators: HTTP, HTTPS, DNS, Telnet, SMTP, SSH, IRC, TCP, UDP, DHCP, ARP,
  ICMP, IPv, LLC
- Size statistics: Tot sum, Min, Max, AVG, Std, Tot size, Number, Magnitue, Radius,
  Covariance, Variance, Weight

## 3. CIC-DDoS2019
- Official page: https://www.unb.ca/cic/datasets/ddos-2019.html
- Copy used: rodrigorosasilva/cic-ddos2019-30gb-full-dataset-csv-files (18 files)
- Licence: redistribution allowed with citation of the dataset and paper
- Collection: two capture days (folders 01-12 and 03-11)
- Size: 70,427,637 rows; 10,174,824 unique feature and label rows
- Missing: Flow Bytes/s. Infinite: Flow Bytes/s, Flow Packets/s
- Labels: BENIGN and DDoS types: DNS, LDAP, MSSQL, NTP, NetBIOS, SNMP, SSDP, UDP,
  UDPLag, Syn, TFTP, Portmap, WebDDoS
- Limitations: many duplicates; conflicting labels; label names differ between days

Columns (88)
- Removed: Unnamed: 0, Flow ID, Source IP, Source Port, Destination IP, Destination Port,
  Timestamp, SimillarHTTP, Inbound
- Protocol and duration: Protocol, Flow Duration
- Packet and byte totals: Total Fwd Packets, Total Backward Packets, Total Length of
  Fwd Packets, Total Length of Bwd Packets, Subflow columns, act_data_pkt_fwd
- Packet length: Fwd, Bwd and overall Max, Min, Mean, Std, Variance, segment sizes,
  Average Packet Size, Down/Up Ratio
- Rates: Flow Bytes/s, Flow Packets/s, Fwd Packets/s, Bwd Packets/s
- Arrival gaps: Flow, Fwd and Bwd IAT columns
- Flags: PSH, URG, FIN, SYN, RST, ACK, CWE and ECE columns
- Header and window: header length columns, Init_Win_bytes columns, min_seg_size_forward
- Bulk: Fwd and Bwd Avg Bytes, Packets and Bulk Rate
- Activity: Active and Idle Mean, Std, Max, Min
- Label: Label

## Descriptive statistics
See reports/tables/. Computed on a 1% random sample of each dataset; infinite values ignored.
