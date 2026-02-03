# 비트코인 가격 표시 페이지

CoinMarketCap API를 사용하여 실시간 비트코인 가격을 표시하는 웹 페이지입니다.

## 파일 구성

- `cmc.html` - 비트코인 가격을 표시하는 웹 페이지
- `server.js` - CoinMarketCap API를 호출하는 Node.js 백엔드 서버

## 사용 방법

### 1. Node.js 설치 확인

터미널에서 Node.js가 설치되어 있는지 확인:

```bash
node --version
```

설치되어 있지 않다면 [nodejs.org](https://nodejs.org)에서 다운로드하여 설치하세요.

### 2. 서버 실행

터미널에서 프로젝트 폴더로 이동 후 서버 실행:

```bash
cd /Users/youbinkang/git/vibe
node server.js
```

서버가 정상적으로 실행되면 다음 메시지가 표시됩니다:
```
Server running at http://localhost:3000/
Bitcoin API endpoint: http://localhost:3000/api/bitcoin
```

### 3. 웹 페이지 열기

서버가 실행 중인 상태에서 브라우저로 `cmc.html` 파일을 엽니다.

```bash
open cmc.html
```

또는 파일을 더블클릭하여 브라우저로 엽니다.

## 기능

- 실시간 비트코인 가격 (USD)
- 24시간 가격 변동률
- 시가총액
- 24시간 거래량
- 1시간, 7일 변동률
- 자동 새로고침 (30초마다)
- 수동 새로고침 버튼

## API 정보

- **API Provider**: CoinMarketCap
- **API Key**: 7d76bb23-d7ad-4e5f-9c1b-668c12c5c2b1
- **Endpoint**: `/v1/cryptocurrency/quotes/latest`

## 문제 해결

### 서버 연결 오류

웹 페이지에서 "데이터를 불러올 수 없습니다" 오류가 발생하면:

1. 터미널에서 `node server.js`가 실행 중인지 확인
2. 포트 3000이 다른 프로그램에 의해 사용 중인지 확인
3. 브라우저 콘솔(F12)에서 에러 메시지 확인

### 포트 변경

포트 3000이 이미 사용 중이라면:

1. `server.js` 파일에서 `PORT` 변수 수정
2. `cmc.html` 파일에서 `API_URL`의 포트 번호 수정
3. 서버 재시작

## 라이센스

이 프로젝트는 학습 및 개인 용도로 자유롭게 사용 가능합니다.
