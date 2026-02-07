import streamlit as st
import google.generativeai as genai

# 페이지 설정
st.set_page_config(
    page_title="영문법 학습 도우미",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 사이드바 - API 키 입력
with st.sidebar:
    st.title("⚙️ 설정")
    api_key = st.text_input(
        "Gemini API 키를 입력하세요:",
        type="password",
        help="Google AI Studio에서 API 키를 발급받으세요: https://aistudio.google.com/app/apikey"
    )
    
    st.divider()
    
    st.markdown("""
    ### 📖 사용 가이드
    1. API 키를 입력하세요
    2. 학습 모드를 선택하세요
    3. 질문이나 문장을 입력하세요
    4. AI의 피드백을 확인하세요
    
    ### 🎯 학습 모드
    - **문법 체크**: 문장의 문법 오류 분석
    - **문법 설명**: 문법 항목 상세 설명
    - **예문 생성**: 문법 활용 예문 제공
    - **연습 문제**: 문법 연습 문제 생성
    """)

# 메인 영역
st.title("📚 영문법 학습 도우미")
st.markdown("**Gemini AI**를 활용한 인터랙티브 영문법 학습 사이트")

# API 키 확인
if not api_key:
    st.warning("⚠️ 먼저 왼쪽 사이드바에서 Gemini API 키를 입력해주세요.")
    st.info("""
    ### API 키 발급 방법
    1. [Google AI Studio](https://aistudio.google.com/app/apikey)에 접속하세요
    2. Google 계정으로 로그인하세요
    3. 'Create API Key' 버튼을 클릭하세요
    4. 생성된 API 키를 복사하여 왼쪽 사이드바에 입력하세요
    """)
    st.stop()

# Gemini API 설정
try:
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel('gemini-2.0-flash-preview')
except Exception as e:
    st.error(f"❌ API 키 설정 중 오류가 발생했습니다: {str(e)}")
    st.stop()

# 세션 상태 초기화
if 'messages' not in st.session_state:
    st.session_state.messages = []

# 학습 모드 선택
learning_mode = st.selectbox(
    "🎯 학습 모드를 선택하세요:",
    ["문법 체크", "문법 설명", "예문 생성", "연습 문제"],
    help="원하는 학습 방식을 선택하세요"
)

# 모드별 시스템 프롬프트
system_prompts = {
    "문법 체크": """당신은 전문 영문법 교사입니다. 사용자가 작성한 영어 문장을 분석하여:
1. 문법 오류를 찾아 명확히 지적
2. 오류가 있는 이유를 설명
3. 올바른 문장으로 수정
4. 관련 문법 규칙을 간단히 설명
친절하고 상세하게 한국어로 답변해주세요.""",

    "문법 설명": """당신은 전문 영문법 교사입니다. 사용자가 질문한 문법 항목에 대해:
1. 문법 규칙을 명확하게 설명
2. 사용 시기와 상황을 설명
3. 쉬운 예문 3-5개 제공
4. 주의해야 할 포인트 설명
학생이 쉽게 이해할 수 있도록 한국어로 상세히 설명해주세요.""",

    "예문 생성": """당신은 전문 영문법 교사입니다. 사용자가 요청한 문법이나 표현에 대해:
1. 일상생활에서 사용 가능한 실용적인 예문 5-7개 생성
2. 각 예문의 한국어 번역 제공
3. 난이도를 다양하게 구성 (쉬움 → 어려움)
4. 예문에서 해당 문법이 어떻게 사용되었는지 간단히 설명
한국어로 답변해주세요.""",

    "연습 문제": """당신은 전문 영문법 교사입니다. 사용자가 요청한 문법에 대해:
1. 난이도별 연습 문제 5개 생성 (빈칸 채우기, 오류 찾기, 문장 완성 등)
2. 각 문제 아래에 정답 제공
3. 정답에 대한 상세한 해설 제공
4. 추가 학습 팁 제공
학생의 학습에 도움이 되도록 한국어로 답변해주세요."""
}

# 대화 히스토리 표시
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# 사용자 입력
if prompt := st.chat_input(f"{'문장을 입력하세요' if learning_mode == '문법 체크' else '질문을 입력하세요'}..."):
    # 사용자 메시지 표시
    with st.chat_message("user"):
        st.markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    # AI 응답 생성
    with st.chat_message("assistant"):
        with st.spinner("AI가 답변을 생성하고 있습니다..."):
            try:
                # 시스템 프롬프트와 사용자 입력 결합
                full_prompt = f"{system_prompts[learning_mode]}\n\n사용자 입력: {prompt}"
                
                # Gemini API 호출
                response = model.generate_content(full_prompt)
                
                # 응답 표시
                st.markdown(response.text)
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": response.text
                })
                
            except Exception as e:
                error_message = f"❌ 오류가 발생했습니다: {str(e)}"
                st.error(error_message)
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": error_message
                })

# 대화 초기화 버튼
if st.session_state.messages:
    if st.button("🔄 대화 초기화", type="secondary"):
        st.session_state.messages = []
        st.rerun()

# 푸터
st.divider()
st.caption("💡 Tip: 더 구체적인 질문을 할수록 더 정확한 답변을 받을 수 있습니다!")
