# 📚 영문법 학습 도우미

Gemini API와 Streamlit을 활용한 인터랙티브 영문법 학습 웹 애플리케이션입니다.

## 🎯 주요 기능

### 4가지 학습 모드
1. **문법 체크**: 작성한 문장의 문법 오류를 분석하고 수정안 제공
2. **문법 설명**: 특정 문법 항목에 대한 상세한 설명 제공
3. **예문 생성**: 문법을 활용한 다양한 실용 예문 제공
4. **연습 문제**: 문법 연습을 위한 문제 생성 및 해설 제공

### 기타 기능
- 💬 대화 히스토리 관리
- 🔒 안전한 API 키 입력
- 📱 반응형 UI 디자인
- 🌐 실시간 AI 피드백

## 🚀 설치 방법

### 1. 필수 패키지 설치
```bash
pip install -r requirements.txt
```

### 2. Gemini API 키 발급
1. [Google AI Studio](https://aistudio.google.com/app/apikey)에 접속
2. Google 계정으로 로그인
3. 'Create API Key' 버튼 클릭
4. 생성된 API 키 복사

## 📖 실행 방법

```bash
streamlit run app.py
```

브라우저가 자동으로 열리며 `http://localhost:8501`에서 애플리케이션을 사용할 수 있습니다.

## 🎮 사용 가이드

1. **API 키 입력**: 왼쪽 사이드바에서 발급받은 Gemini API 키를 입력
2. **학습 모드 선택**: 원하는 학습 모드를 선택
3. **질문 입력**: 채팅창에 문장이나 질문을 입력
4. **AI 피드백 확인**: AI가 생성한 답변을 확인하고 학습

## 🛠 기술 스택

- **Frontend**: Streamlit
- **AI Model**: Gemini 2.0 Flash Preview
- **Language**: Python 3.8+

## 📝 라이선스

이 프로젝트는 교육 목적으로 제작되었습니다.

## 🙋‍♂️ 지원

문제가 발생하거나 질문이 있으시면 이슈를 생성해주세요.
