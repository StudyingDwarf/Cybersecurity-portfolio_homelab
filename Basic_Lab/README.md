# Cybersecurity-portfolio_homelab

# 홈랩 구성
- 홈랩을 구성하여 사이버 보안 지식을 실습 및 공부할 수 있는 환경을 구축
- 기존 직접 작성해본 프로젝트를 빠르게 재구성하여 반복 숙달

## 환경
- Virtual Box를 사용하여 환경 구성
- Ubuntu 2대 (Target machine은 openssh를 통해 취약점 생성)

## 1차 진행 단계 
1. 호스트 전용 네트워크로 연결
   - 외부 네트워크와 문제를 최소화하기 위해 격리된 네트워크로 구성
2. 서로 핑 체크 성공

   <img width="554" height="91" alt="nmap ping" src="https://github.com/user-attachments/assets/0d46bbcf-fce8-4e95-a4f7-8eab642e0c2e" />
   
   <img width="784" height="336" alt="타겟에서 어택으로 핑교환" src="https://github.com/user-attachments/assets/0845d79b-dd30-4f4f-83a9-d0b1e99b3c7a" />
   
<!-- 여기에 핑 성공 스크린샷 -->
3. Nmap을 활용 (Attack machine을 주로 사용)
   -  네트워크 스캔
   -  Target의 포트 스캔
     <img width="1051" height="153" alt="타겟 포트 스캔" src="https://github.com/user-attachments/assets/f6f1862f-28bc-4c18-a1d7-0719072a7980" />

   -  Target의 서비스 버전 확인
     <img width="1108" height="185" alt="nmap 서비스 버전 확인" src="https://github.com/user-attachments/assets/22112d05-83c6-48fb-9be3-897f0e62975d" />


 <!-- 여기에 포트스캔 결과 스크린샷 -->
4. 확인된 열린 포트로 로그인 시도
5. Target에서 로그 확인
   - auth.log에서 grep으로 비정상 로그인 시도 확인
   - 192.168.56.101에서 target01 계정으로 실패 기록 확인
   - 15:42~15:46 사이에 집중적으로 시도된 것으로 확인
     <img width="1088" height="202" alt="10회 시도 target 로그" src="https://github.com/user-attachments/assets/31cdf595-8fa2-4a56-ad53-d748e44bc1ad" />
   - hydra를 통한 brute force 시도
     <img width="1353" height="266" alt="hydra 시도" src="https://github.com/user-attachments/assets/93084107-93de-4fc8-9959-b1b4d87c5cfc" />
   - target에서 로그 확인
     <img width="1092" height="127" alt="hydra target 확인" src="https://github.com/user-attachments/assets/d1f006c3-4dd0-4ab1-ace6-0d2068d1cabe" />



     
<!-- 여기에 grep 결과 스크린샷 -->
6. python으로 자동화 시도
   <img width="685" height="36" alt="Target에서 간단 자동화 시도" src="https://github.com/user-attachments/assets/aa7d6dca-1f2b-4270-893f-0688cdd45f3e" />
