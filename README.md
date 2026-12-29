# Playwright 로그인 테스트 자동화 (개인 실습)

Sauce Labs가 제공하는 연습용 사이트 [saucedemo.com](https://www.saucedemo.com)의 로그인 기능을 Playwright(Python)와 pytest로 검증합니다.

## 테스트 케이스

| ID | 조건 | 기대 결과 |
|---|---|---|
| TC01 | 정상 계정 로그인, 메뉴 이동, 로그아웃 | Dynamic Catalog 3개 화면 상품 노출, About 이동 후 복귀, 로그아웃 후 로그인 화면 |
| TC02 | 잠긴 계정 | 잠금 안내 노출, 로그인 화면 유지 |
| TC03 | 틀린 비밀번호 | 불일치 안내 노출, 로그인 화면 유지 |
| TC04 | 아이디 미입력 | 아이디 필수 안내 노출, 로그인 화면 유지 |
| TC05 | 비밀번호 미입력 | 비밀번호 필수 안내 노출, 로그인 화면 유지 |
| TC06 | 등록되지 않은 계정 | 불일치 안내 노출, 로그인 화면 유지 |
| TC07 | 아이디·비밀번호 모두 미입력 | 아이디 필수 안내 노출, 로그인 화면 유지 |

## 구성

- 공통 로그인 동작은 `login()` 함수로 분리
- 실패 케이스는 `pytest.mark.parametrize`로 데이터만 바꿔 실행

## 실행 방법 (macOS)

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install pytest-playwright pytest-html
playwright install chromium
pytest --html=report.html --self-contained-html
```

## 결과

7건 전부 통과 (Chromium)

## 실패 분석 연습

기대 문구를 일부러 틀리게 넣어 실패시킨 뒤, Trace Viewer에서 실패 단계와 당시 화면을 확인해 제품 결함이 아닌 기대값 오류임을 구분했습니다.

```bash
pytest --tracing retain-on-failure
playwright show-trace test-results/*/trace.zip
```

## 참고

기본 코드는 생성형 AI의 도움을 받아 작성했고, TC06·TC07을 직접 추가했습니다.
