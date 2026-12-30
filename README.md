<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="./assets/hero-m-dark.svg" />
  <source media="(max-width: 600px) and (prefers-color-scheme: light)" srcset="./assets/hero-m-light.svg" />
  <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/hero-light.svg" />
  <img src="./assets/hero-light.svg" width="100%" alt="이현정 Hyunjung Lee. 누가 무엇에 접근할 수 있는지부터 설계합니다. 권한 설계부터 CI까지, 안전하게 굴러가는 서비스를 만듭니다. Backend · DevOps · Security." />
</picture>

<a href="mailto:lhj020731@gmail.com"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/contact-dark.svg" /><img src="./assets/contact-light.svg" height="34" alt="Email lhj020731@gmail.com" /></picture></a>

[About](#about) · [Timeline](#timeline) · [Projects](#projects) · [Security](#security) · [Tech Stack](#tech-stack) · [Certifications](#certifications) · [Education](#education--activities)

## About

접근 통제는 보안을 공부할 때부터 꾸준히 관심을 둔 주제입니다.
학부 때는 논문과 ISMS-P 모의 컨설팅에서 정책으로 다뤘고, 개발을 시작한 뒤로는 Spring Security 설정이나 CI·브랜치 보호 규칙처럼 서비스와 개발 과정 안에서 직접 구현하고 있습니다.

*Backend & DevOps developer with a security background, focused on access control and CI/CD.*

## Timeline

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="./assets/timeline-m-dark.svg" />
  <source media="(max-width: 600px) and (prefers-color-scheme: light)" srcset="./assets/timeline-m-light.svg" />
  <source media="(prefers-color-scheme: dark)" srcset="./assets/timeline-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/timeline-light.svg" />
  <img src="./assets/timeline-light.svg" width="100%" alt="2021 동아리 운영진, SW 교육 봉사. 2022 동아리 공동회장, ACK 최우수상. 2023 ISMS-P 컨설팅, 포렌식 스터디, 해커톤 장려상, KISA 리버싱. 2024 CISC-S 논문, KISA 중급 훈련, 정보처리기사. 2025 학부 졸업, WEARUP, DreamLens, SQLD. 2026 SKALA 4기, TAKI, 리눅스마스터." />
</picture>

## Projects

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="./assets/project-taki-m-dark.svg" />
  <source media="(max-width: 600px) and (prefers-color-scheme: light)" srcset="./assets/project-taki-m-light.svg" />
  <source media="(prefers-color-scheme: dark)" srcset="./assets/project-taki-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/project-taki-light.svg" />
  <img src="./assets/project-taki-light.svg" width="100%" alt="01 TAKI. SKALA 최종 프로젝트, 5인 팀, 비공개 저장소. Python, FastAPI, LangGraph, Docker, Kubernetes." />
</picture>

**설계 문서·소스코드 보안 취약점 진단 서비스**

- DevOps/Infra와 백엔드 담당. 평가용 벤치마크의 정답 데이터와 버전 관리를 맡음
- GitHub Actions CI, 브랜치 보호 룰셋 6개, CODEOWNERS 설정 (병합 PR 12건, 저장소 7개)
- 인프라 구성안 작성, Docker·Kubernetes 매니페스트 초안, 자료 보관·삭제 기준 정리

<a href="https://github.com/dlkara/DreamLens"><picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="./assets/project-dreamlens-m-dark.svg" />
  <source media="(max-width: 600px) and (prefers-color-scheme: light)" srcset="./assets/project-dreamlens-m-light.svg" />
  <source media="(prefers-color-scheme: dark)" srcset="./assets/project-dreamlens-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/project-dreamlens-light.svg" />
  <img src="./assets/project-dreamlens-light.svg" width="100%" alt="02 DreamLens. 3인 팀, 팀장, 약 1개월. Django, MySQL, OpenAI API, FAISS." />
</picture></a>

**꿈 해석과 기록 웹 서비스**

- 키워드를 조합해 꿈을 해석하는 LLM 기능과 월별 리포트(차트, 워드클라우드) 구현
- 서비스 흐름과 스토리보드를 짜고 일정 관리와 배포 담당
- OpenAI API 키와 DB 접속 정보를 환경변수로 분리

<a href="https://github.com/dlkara/WEARUP"><picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="./assets/project-wearup-m-dark.svg" />
  <source media="(max-width: 600px) and (prefers-color-scheme: light)" srcset="./assets/project-wearup-m-light.svg" />
  <source media="(prefers-color-scheme: dark)" srcset="./assets/project-wearup-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/project-wearup-light.svg" />
  <img src="./assets/project-wearup-light.svg" width="100%" alt="03 WEARUP. 3인 팀, PM, 약 5주. Spring Boot, Spring Security, MySQL, AWS." />
</picture></a>

**의류 구독·대여 서비스**

- 게시글, 첨부파일, 댓글 CRUD와 관리자 매출·회원 관리 화면 구현
- Spring Security로 익명·일반·브랜드 사용자별 접근 가능한 페이지와 메뉴 분기 구현
- AWS EC2, RDS에 배포

<details>
<summary><b>More projects</b></summary>
<br />

<a href="https://github.com/dlkara/Guess-The-Country"><picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="./assets/project-guess-the-country-m-dark.svg" />
  <source media="(max-width: 600px) and (prefers-color-scheme: light)" srcset="./assets/project-guess-the-country-m-light.svg" />
  <source media="(prefers-color-scheme: dark)" srcset="./assets/project-guess-the-country-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/project-guess-the-country-light.svg" />
  <img src="./assets/project-guess-the-country-light.svg" width="100%" alt="04 Guess The Country. 1인 개발, 약 1주. JavaScript, jQuery, Vercel Functions." />
</picture></a>

**위도·경도로 나라를 맞히는 지리 게임**

- 무작위 좌표를 나라로 바꾸고 이미지·수도·국기 힌트를 단계별로 제공
- 외부 API 키는 서버리스 함수 환경변수에만 두고, 응답 보안 헤더 설정

<a href="https://github.com/dlkara/weather-now"><picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="./assets/project-weathernow-m-dark.svg" />
  <source media="(max-width: 600px) and (prefers-color-scheme: light)" srcset="./assets/project-weathernow-m-light.svg" />
  <source media="(prefers-color-scheme: dark)" srcset="./assets/project-weathernow-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/project-weathernow-light.svg" />
  <img src="./assets/project-weathernow-light.svg" width="100%" alt="05 WeatherNow. 1인 개발, SKALA 과제 확장. Vue 3, Pinia, Leaflet, Vite." />
</picture></a>

**위치 기반 날씨 조회와 지도 SPA**

- 현재 위치 날씨, 행정구역 검색, 즐겨찾기, 전국 지도
- [데모 사이트](https://skala-vue-ochre.vercel.app)

</details>

## Security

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

## Tech Stack

<p>
<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/label-backend-dark.svg" /><img src="./assets/label-backend-light.svg" height="18" alt="Backend" /></picture><br />
<a href="https://openjdk.org"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/chip-java-dark.svg" /><img src="./assets/chip-java-light.svg" height="34" alt="Java" /></picture></a> <a href="https://spring.io/projects/spring-boot"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/chip-spring-boot-dark.svg" /><img src="./assets/chip-spring-boot-light.svg" height="34" alt="Spring Boot" /></picture></a> <a href="https://spring.io/projects/spring-security"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/chip-spring-security-dark.svg" /><img src="./assets/chip-spring-security-light.svg" height="34" alt="Spring Security" /></picture></a> <a href="https://www.python.org"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/chip-python-dark.svg" /><img src="./assets/chip-python-light.svg" height="34" alt="Python" /></picture></a> <a href="https://www.djangoproject.com"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/chip-django-dark.svg" /><img src="./assets/chip-django-light.svg" height="34" alt="Django" /></picture></a> <a href="https://fastapi.tiangolo.com"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/chip-fastapi-dark.svg" /><img src="./assets/chip-fastapi-light.svg" height="34" alt="FastAPI" /></picture></a>
</p>

<p>
<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/label-devops-dark.svg" /><img src="./assets/label-devops-light.svg" height="18" alt="DevOps" /></picture><br />
<a href="https://www.docker.com"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/chip-docker-dark.svg" /><img src="./assets/chip-docker-light.svg" height="34" alt="Docker" /></picture></a> <a href="https://kubernetes.io"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/chip-kubernetes-dark.svg" /><img src="./assets/chip-kubernetes-light.svg" height="34" alt="Kubernetes" /></picture></a> <a href="https://github.com/features/actions"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/chip-github-actions-dark.svg" /><img src="./assets/chip-github-actions-light.svg" height="34" alt="GitHub Actions" /></picture></a> <a href="https://aws.amazon.com"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/chip-aws-dark.svg" /><img src="./assets/chip-aws-light.svg" height="34" alt="AWS" /></picture></a> <a href="https://www.kernel.org"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/chip-linux-dark.svg" /><img src="./assets/chip-linux-light.svg" height="34" alt="Linux" /></picture></a>
</p>

<p>
<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/label-data-dark.svg" /><img src="./assets/label-data-light.svg" height="18" alt="Data" /></picture><br />
<a href="https://www.mysql.com"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/chip-mysql-dark.svg" /><img src="./assets/chip-mysql-light.svg" height="34" alt="MySQL" /></picture></a> <a href="https://www.postgresql.org"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/chip-postgresql-dark.svg" /><img src="./assets/chip-postgresql-light.svg" height="34" alt="PostgreSQL" /></picture></a>
</p>

<p>
<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/label-ai-dark.svg" /><img src="./assets/label-ai-light.svg" height="18" alt="AI" /></picture><br />
<a href="https://platform.openai.com"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/chip-openai-api-dark.svg" /><img src="./assets/chip-openai-api-light.svg" height="34" alt="OpenAI API" /></picture></a> <a href="https://www.langchain.com/langgraph"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/chip-langgraph-dark.svg" /><img src="./assets/chip-langgraph-light.svg" height="34" alt="LangGraph" /></picture></a> <a href="https://github.com/facebookresearch/faiss"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/chip-faiss-dark.svg" /><img src="./assets/chip-faiss-light.svg" height="34" alt="FAISS" /></picture></a>
</p>

<p>
<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/label-security-dark.svg" /><img src="./assets/label-security-light.svg" height="18" alt="Security" /></picture><br />
<a href="https://www.wireshark.org"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/chip-wireshark-dark.svg" /><img src="./assets/chip-wireshark-light.svg" height="34" alt="Wireshark" /></picture></a> <a href="https://www.sourceware.org/gdb/"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/chip-gdb-dark.svg" /><img src="./assets/chip-gdb-light.svg" height="34" alt="GDB" /></picture></a> <a href="https://hex-rays.com/ida-pro"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/chip-ida-dark.svg" /><img src="./assets/chip-ida-light.svg" height="34" alt="IDA" /></picture></a> <a href="https://x64dbg.com"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/chip-x64dbg-dark.svg" /><img src="./assets/chip-x64dbg-light.svg" height="34" alt="x64dbg" /></picture></a> <a href="https://www.sleuthkit.org/sleuthkit/"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/chip-the-sleuth-kit-dark.svg" /><img src="./assets/chip-the-sleuth-kit-light.svg" height="34" alt="The Sleuth Kit" /></picture></a>
</p>

<p>
<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/label-frontend-dark.svg" /><img src="./assets/label-frontend-light.svg" height="18" alt="Frontend" /></picture><br />
<a href="https://vuejs.org"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/chip-vue-js-dark.svg" /><img src="./assets/chip-vue-js-light.svg" height="34" alt="Vue.js" /></picture></a> <a href="https://developer.mozilla.org/docs/Web/JavaScript"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/chip-javascript-dark.svg" /><img src="./assets/chip-javascript-light.svg" height="34" alt="JavaScript" /></picture></a>
</p>
<details>
<summary><b>Skill map</b>: 어디서 썼는지 보기</summary>
<br />

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="./assets/skillmap-m-dark.svg" />
  <source media="(max-width: 600px) and (prefers-color-scheme: light)" srcset="./assets/skillmap-m-light.svg" />
  <source media="(prefers-color-scheme: dark)" srcset="./assets/skillmap-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/skillmap-light.svg" />
  <img src="./assets/skillmap-light.svg" width="100%" alt="Skill map (채운 점: 프로젝트에서 직접 사용, 빈 원: 실습·교육). Java·Spring Boot: WEARUP, SKALA 실습. Spring Security: WEARUP. Python: DreamLens, SKALA 실습. Django: DreamLens. MySQL: DreamLens, WEARUP. Docker: TAKI, SKALA 실습. Kubernetes: TAKI, SKALA 실습. GitHub Actions: TAKI. AWS: WEARUP. OpenAI API: DreamLens. Wireshark·Sleuth Kit: 보안 활동. GDB·IDA·x64dbg: 보안 활동." />
</picture>

</details>

## Certifications

<p>
<a href="https://www.ihd.or.kr"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/cert-linux-master-dark.svg" /><img src="./assets/cert-linux-master-light.svg" height="34" alt="리눅스마스터 2급 (2026.07)" /></picture></a> <a href="https://www.dataq.or.kr"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/cert-sqld-dark.svg" /><img src="./assets/cert-sqld-light.svg" height="34" alt="SQLD (2025.06)" /></picture></a> <a href="https://www.q-net.or.kr"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/cert-engineer-ip-dark.svg" /><img src="./assets/cert-engineer-ip-light.svg" height="34" alt="정보처리기사 (2024.06)" /></picture></a> <a href="https://learn.microsoft.com/credentials/certifications/security-compliance-and-identity-fundamentals/"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/cert-sc-900-dark.svg" /><img src="./assets/cert-sc-900-light.svg" height="34" alt="Microsoft SC-900 (2023.10)" /></picture></a>
</p>

## Education & Activities

- 성신여자대학교 융합보안공학과 졸업 (2025.08, 학점 3.99/4.5)
- SKALA 4기 (2026): Spring Boot·Spring AI, Kubernetes·GitOps, Agentic RAG·MCP를 실습하고 최종 프로젝트 TAKI 진행
- 코리아IT아카데미 AI 활용 소프트웨어 개발 및 응용과정 (2025.02 ~ 2025.08, 940시간)
- 융합보안공학과 전공 동아리 운영진, 2022년 공동회장 (2021.03 ~ 2023.01)
- SW 교육 봉사: 코드클럽, 온드림스쿨 다빈치교실

---

채용·협업 문의는 [lhj020731@gmail.com](mailto:lhj020731@gmail.com)으로 연락 주세요.
