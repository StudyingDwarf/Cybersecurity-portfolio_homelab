# Packet Capture

## 목표
- tcpdump를 사용해 홈랩 네트워크의 패킷을 캡처
- ICMP(핑) 트래픽을 확인하고 파일로 저장

## 환경
- VM 2대 Attack, Target (Ubuntu)
- 인터페이스: enp0s8 (호스트 전용 네트워크)

## 진행 내용

1. 인터페이스 확인
   - Attack 확인
     <img width="853" height="395" alt="어택 ip 조회" src="https://github.com/user-attachments/assets/c1476d82-a1d7-443f-9642-7b5498d7f3a6" />
   - Target 확인
     <img width="883" height="394" alt="타겟 ip 조회" src="https://github.com/user-attachments/assets/e28fdbef-72ea-48b3-b5f5-d9f026604748" />

2. tcpdump로 ICMP 패킷 캡처
   ```bash
   sudo tcpdump -i enp0s8 -c 20 icmp
   ```
   - tcpdump 실행
     <img width="731" height="90" alt="어택 tcpdump 실행" src="https://github.com/user-attachments/assets/046ece06-175e-48a8-9053-69ed367dd57d" />

   - 파일 생성 확인
     <img width="795" height="42" alt="파일 생성 확인" src="https://github.com/user-attachments/assets/61c045c2-d529-4daf-a6c2-691ddb3fa848" />

3. 저장한 파일 확인 및 분석
   ```bash
   tcpdump -r ping_capture.pcap
   ```
    <img width="1023" height="399" alt="확인" src="https://github.com/user-attachments/assets/b05fa9a4-0c23-4ef2-b182-6fecdd71a155" />

    - 출력 내용 해석
      - ICMP echo request : 핑을 보낸 쪽 (요청)
      - ICMP echo reply : 핑을 받은 쪽의 응답
      - 192.168.56.102 > AttackMachine01 : 타겟에서 어택으로 응답
      - seq 1, seq 2... : 핑의 순서 번호
      - request와 reply가 쌍으로 나타나는 것을 확인 -> 통신이 정상적으로 이루어짐

## 결과
- 호스트 전용 네트워크에서 ICMP 트래픽 캡처 완료
- echo request와 reply가 정상적으로 오가는 것을 확인
- 캡처 결과를 .pcap 파일로 저장하고 재확인
