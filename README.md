<p>
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="./assets/hero-m-dark.svg" />
  <source media="(max-width: 600px) and (prefers-color-scheme: light)" srcset="./assets/hero-m-light.svg" />
  <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/hero-light.svg" />
  <img src="./assets/hero-light.svg" width="100%" alt="이현정 Hyunjung Lee. 누가 무엇에 접근할 수 있는지부터 설계합니다. 권한 설계부터 CI까지, 안전하게 굴러가는 서비스를 만듭니다." />
</picture>
</p>

학부 때는 논문과 ISMS-P 모의 컨설팅에서 접근 통제를 정책으로 다뤘고, 개발을 시작한 뒤로는 Spring Security 설정과 CI, 브랜치 보호 규칙으로 직접 구현합니다.

## Projects

### 🔍 TAKI

설계 문서와 소스코드의 보안 취약점을 진단하는 서비스  
`Python` `FastAPI` `LangGraph` `Docker` `Kubernetes`

- SKALA 최종 프로젝트, 5인 팀, 비공개 저장소
- DevOps/Infra와 백엔드 담당, 평가용 벤치마크의 정답 데이터와 버전 관리
- GitHub Actions CI, 브랜치 보호 룰셋 6개, CODEOWNERS 설정 (병합 PR 12건, 저장소 7개)

<details>
<summary>작업 흐름 보기</summary>
<br />

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="./assets/taki-flow-m-dark.svg" />
  <source media="(max-width: 600px) and (prefers-color-scheme: light)" srcset="./assets/taki-flow-m-light.svg" />
  <source media="(prefers-color-scheme: dark)" srcset="./assets/taki-flow-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/taki-flow-light.svg" />
  <img src="./assets/taki-flow-light.svg" width="100%" alt="TAKI 작업 흐름: Pull Request (기능 브랜치에서 작성) → GitHub Actions CI (자동 검사) → CODEOWNERS (담당자 리뷰) → main 병합 (브랜치 보호 룰셋 6개)" />
</picture>

</details>

### 🔮 [DreamLens](https://github.com/dlkara/DreamLens-secure)

꿈을 해석하고 기록하는 웹 서비스  
`Django` `MySQL` `OpenAI API` `FAISS`

- 3인 팀 팀장, 약 1개월
- 키워드를 조합해 꿈을 해석하는 LLM 기능과 월별 리포트(차트, 워드클라우드) 구현
- 서비스 흐름과 스토리보드 작성, 일정 관리와 배포 담당

<details>
<summary>화면 보기</summary>
<br />

<img src="./assets/screens/dreamlens-interpret.jpg" width="49%" alt="DreamLens 꿈 해석 화면: 꿈 내용을 입력하면 꿈 종류와 해석을 보여 줌" />
<img src="./assets/screens/dreamlens-report.jpg" width="49%" alt="DreamLens 월별 리포트 화면: 꿈 종류별 분포 차트" />

</details>

### 👕 [WEARUP](https://github.com/dlkara/WEARUP-secure)

의류 구독과 대여 서비스  
`Spring Boot` `Spring Security` `MySQL` `AWS`

- 3인 팀 PM, 약 5주
- Spring Security로 익명, 일반, 브랜드 사용자별 접근 가능한 페이지와 메뉴 분기
- 게시글, 첨부파일, 댓글 CRUD와 관리자 매출, 회원 관리 화면 구현, AWS EC2와 RDS에 배포

<details>
<summary>화면 보기</summary>
<br />

<img src="./assets/screens/wearup-suspend.jpg" width="100%" alt="WEARUP 화면: 왼쪽은 정지된 회원이 보는 상품 화면(대여 불가), 오른쪽은 관리자의 정지 계정 관리 화면" />
<br /><sub>왼쪽은 정지된 회원이 보는 상품 화면, 오른쪽은 관리자의 정지 계정 관리 화면</sub>

</details>

## Tech Stack

| Backend | DevOps |
| :--- | :--- |
| ![Java](https://img.shields.io/badge/Java-57606a?style=flat-square&logo=openjdk&logoColor=white) ![Spring Boot](https://img.shields.io/badge/Spring%20Boot-57606a?style=flat-square&logo=springboot&logoColor=white) ![Spring Security](https://img.shields.io/badge/Spring%20Security-57606a?style=flat-square&logo=springsecurity&logoColor=white) ![Python](https://img.shields.io/badge/Python-57606a?style=flat-square&logo=python&logoColor=white) ![Django](https://img.shields.io/badge/Django-57606a?style=flat-square&logo=django&logoColor=white) ![FastAPI](https://img.shields.io/badge/FastAPI-57606a?style=flat-square&logo=fastapi&logoColor=white) ![MySQL](https://img.shields.io/badge/MySQL-57606a?style=flat-square&logo=mysql&logoColor=white) ![PostgreSQL](https://img.shields.io/badge/PostgreSQL-57606a?style=flat-square&logo=postgresql&logoColor=white) | ![Docker](https://img.shields.io/badge/Docker-57606a?style=flat-square&logo=docker&logoColor=white) ![Kubernetes](https://img.shields.io/badge/Kubernetes-57606a?style=flat-square&logo=kubernetes&logoColor=white) ![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-57606a?style=flat-square&logo=githubactions&logoColor=white) ![AWS](https://img.shields.io/badge/AWS-57606a?style=flat-square&logo=amazonaws&logoColor=white) ![Linux](https://img.shields.io/badge/Linux-57606a?style=flat-square&logo=linux&logoColor=white) |
| **AI** | **Security** |
| ![OpenAI API](https://img.shields.io/badge/OpenAI%20API-57606a?style=flat-square&logo=openai&logoColor=white) ![LangGraph](https://img.shields.io/badge/LangGraph-57606a?style=flat-square) ![FAISS](https://img.shields.io/badge/FAISS-57606a?style=flat-square) | ![Wireshark](https://img.shields.io/badge/Wireshark-57606a?style=flat-square&logo=wireshark&logoColor=white) ![GDB](https://img.shields.io/badge/GDB-57606a?style=flat-square) ![IDA](https://img.shields.io/badge/IDA-57606a?style=flat-square) ![x64dbg](https://img.shields.io/badge/x64dbg-57606a?style=flat-square) ![The Sleuth Kit](https://img.shields.io/badge/The%20Sleuth%20Kit-57606a?style=flat-square) |

## Background

- 성신여자대학교 융합보안공학과 졸업 (2025.08)
- SKALA 4기 (2026), 코리아IT아카데미 AI 활용 소프트웨어 개발 및 응용과정 (940시간)
- CISC-S 2024 논문 제3저자, ACK 2022 최우수상, 2023 융합보안해커톤 장려상
- 리눅스마스터 2급, SQLD, 정보처리기사, Microsoft SC-900

<details>
<summary>자세히 보기</summary>
<br />

**Education & Activities**

- 성신여자대학교 융합보안공학과 졸업 (2025.08, 학점 3.99/4.5)
- SKALA 4기 (2026): Spring Boot와 Spring AI, Kubernetes와 GitOps, Agentic RAG와 MCP를 실습하고 최종 프로젝트 TAKI 진행
- 코리아IT아카데미 AI 활용 소프트웨어 개발 및 응용과정 (2025.02 ~ 2025.08, 940시간)
- 융합보안공학과 전공 동아리 운영진, 2022년 공동회장 (2021.03 ~ 2023.01)
- SW 교육 봉사: 코드클럽, 온드림스쿨 다빈치교실

**Certifications**

- 리눅스마스터 2급 (2026.07)
- SQLD (2025.06)
- 정보처리기사 (2024.06)
- Microsoft SC-900 (2023.10)

**Research**

- 클라우드 환경에서의 국가핵심기술 보호조치 연구: 접근통제 중심으로 (CISC-S 2024, 제3저자)
- 자율주행 AI 적대적 공격 방어 (한이음 ICT 멘토링, ACK 2022 최우수상, 팀)

**Practice**

- ISMS-P 모의 컨설팅 (2023, 8인 팀)
- 디지털 포렌식 스터디 (2023, 4인): DFC 문제 3개 담당, picoCTF 포렌식 문제 풀이 기록
- Linux, GDB 바이너리 분석

**Awards**

- 2023 융합보안해커톤 장려상: 큐싱 대응 아이디어 (4인 팀)

**Training**

- KISA 리버스 엔지니어링, 리버스 코드 엔지니어링, 악성 실행파일 분석
- MITRE ATT&CK 이해와 활용, KISIA 블록체인 융합보안

</details>

---

채용이나 협업 문의는 [lhj020731@gmail.com](mailto:lhj020731@gmail.com)으로 연락 주세요.
