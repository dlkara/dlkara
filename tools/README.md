# 프로필 이미지 생성 도구

프로필 README의 배너와 TAKI 작업 흐름도는
`gen_assets.py`가 만든 SVG입니다. 문구나 연도를 바꿀 때는 SVG를 직접 고치지 말고
이 스크립트의 내용을 고친 뒤 다시 생성하세요.

## 처음 한 번만: 준비

Python 3.10 이상과 Node.js가 필요합니다. 저장소 루트에서 실행합니다.

```bash
pip install -r tools/requirements.txt
```

```bash
npm install --prefix tools
```

`tools/node_modules/`에는 Pretendard 글꼴과 JetBrains Mono 글꼴이 들어갑니다.
`.gitignore`에 있어서 저장소에는 올라가지 않습니다.

## 고치고 다시 만들기

1. `tools/gen_assets.py` 위쪽의 **CONTENT** 부분을 고칩니다.
2. 저장소 루트에서 실행합니다.

```bash
python tools/gen_assets.py
```

3. `assets/` 폴더의 SVG가 새로 만들어집니다. README.md에서 같이 고쳐야 할 부분이 있으면 아래 표를 보세요.

| 바꾸고 싶은 것 | CONTENT에서 고칠 곳 | README.md도 고칠 것 |
|:--|:--|:--|
| 배너 문장 | `HERO`의 `line`, `sub` (모바일용 `line_m`, `sub_m`도 같이) | 배너 `alt` 문구 |
| TAKI 작업 흐름 | `TAKI_FLOW` | 흐름도 `alt` 문구 |
| 색 | `THEMES` (라이트·다크 각각) | 없음 |

## 파일 이름 규칙

- `이름-light.svg`, `이름-dark.svg`: GitHub 테마에 따라 바뀜
- `이름-m-light.svg`, `이름-m-dark.svg`: 화면 폭 600px 이하(휴대폰)용

## 참고

- 각 SVG에는 실제로 쓰인 글자만 잘라 낸 글꼴이 들어 있어서, 어느 기기에서 보든 같은 글꼴로 보입니다.
- 다시 생성하면 내용이 같아도 글꼴 데이터 안의 생성 시각 때문에 파일이 바뀐 것으로 나올 수 있습니다. 보이는 모습은 같습니다.
