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

## Timeline

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="./assets/timeline-m-dark.svg" />
  <source media="(max-width: 600px) and (prefers-color-scheme: light)" srcset="./assets/timeline-m-light.svg" />
  <source media="(prefers-color-scheme: dark)" srcset="./assets/timeline-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/timeline-light.svg" />
  <img src="./assets/timeline-light.svg" width="100%" alt="2021 동아리 운영진, SW 교육 봉사. 2022 동아리 공동회장, ACK 최우수상. 2023 ISMS-P 컨설팅, 해커톤 장려상. 2024 CISC-S 논문, 정보처리기사. 2025 학부 졸업, WEARUP, DreamLens. 2026 SKALA 4기, TAKI." />
</picture>

## Projects

<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/project-taki-dark.svg" /><img src="./assets/project-taki-light.svg" height="26" alt="TAKI" /></picture>  
설계 문서와 소스코드의 보안 취약점을 진단하는 서비스 (SKALA 최종 프로젝트, 5인 팀, 비공개)  
DevOps/Infra와 백엔드를 맡아 GitHub Actions CI와 브랜치 보호 룰셋을 설정

<p>
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="./assets/taki-flow-m-dark.svg" />
  <source media="(max-width: 600px) and (prefers-color-scheme: light)" srcset="./assets/taki-flow-m-light.svg" />
  <source media="(prefers-color-scheme: dark)" srcset="./assets/taki-flow-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/taki-flow-light.svg" />
  <img src="./assets/taki-flow-light.svg" width="100%" alt="TAKI 작업 흐름: Pull Request (기능 브랜치에서 작성) → GitHub Actions CI (자동 검사) → CODEOWNERS (담당자 리뷰) → main 병합 (브랜치 보호 룰셋 6개)" />
</picture>
</p>

<a href="https://github.com/dlkara/DreamLens"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/project-dreamlens-dark.svg" /><img src="./assets/project-dreamlens-light.svg" height="26" alt="DreamLens" /></picture></a>  
꿈을 해석하고 기록하는 웹 서비스 (3인 팀, 팀장, 약 1개월)  
LLM 꿈 해석 기능과 월별 리포트를 구현

<p>
<img src="./assets/screens/dreamlens-interpret.jpg" width="49%" alt="DreamLens 꿈 해석 화면: 꿈 내용을 입력하면 꿈 종류와 해석을 보여 줌" />
<img src="./assets/screens/dreamlens-report.jpg" width="49%" alt="DreamLens 월별 리포트 화면: 꿈 종류별 분포 차트" />
</p>

<a href="https://github.com/dlkara/WEARUP"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/project-wearup-dark.svg" /><img src="./assets/project-wearup-light.svg" height="26" alt="WEARUP" /></picture></a>  
의류 구독과 대여 서비스 (3인 팀, PM, 약 5주)  
Spring Security로 사용자 유형에 따라 볼 수 있는 페이지와 메뉴를 나눔

<p>
<img src="./assets/screens/wearup-suspend.jpg" width="100%" alt="WEARUP 화면: 왼쪽은 정지된 회원이 보는 상품 화면(대여 불가), 오른쪽은 관리자의 정지 계정 관리 화면" />
<br /><sub>왼쪽은 정지된 회원이 보는 상품 화면, 오른쪽은 관리자의 정지 계정 관리 화면</sub>
</p>

## Tech Stack

- **Backend**: Java, Spring Boot, Spring Security, Python, Django, FastAPI, MySQL, PostgreSQL
- **DevOps**: Docker, Kubernetes, GitHub Actions, AWS, Linux
- **AI**: OpenAI API, LangGraph, FAISS
- **Security**: Wireshark, GDB, IDA, x64dbg, The Sleuth Kit

<details>
<summary><h2>Experience &amp; Education</h2></summary>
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

## Contact

채용이나 협업 문의는 메일로 연락 주세요.

<a href="mailto:lhj020731@gmail.com"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/contact-dark.svg" /><img src="./assets/contact-light.svg" height="34" alt="Email lhj020731@gmail.com" /></picture></a>
