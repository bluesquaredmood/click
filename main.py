import time
import streamlit as st
from streamlit_autorefresh import st_autorefresh

# ------------ 기본 설정 ------------
st.set_page_config(page_title="10초 클릭 게임", page_icon="⏱️", layout="centered")
GAME_SEC = 10

# ------------ 상태 초기화 ------------
for k, v in {
    "running": False,
    "started_at": None,
    "time_left": GAME_SEC,
    "score": 0,
    "best": 0,
}.items():
    if k not in st.session_state:
        st.session_state[k] = v

# ------------ 헤더 ------------
st.title("⏱️ 10초 클릭 게임")
st.caption("시작을 누른 뒤 10초 동안 'CLICK!' 버튼을 최대한 많이 눌러보세요.")

# ------------ 컨트롤 버튼 ------------
c1, c2 = st.columns(2)
with c1:
    if st.button("게임 시작 / 재시작", type="primary"):
        st.session_state.running = True
        st.session_state.score = 0
        st.session_state.started_at = time.time()
        st.session_state.time_left = GAME_SEC
with c2:
    if st.button("정지"):
        st.session_state.running = False

st.divider()

# ------------ 시간 갱신 ------------
if st.session_state.running and st.session_state.started_at is not None:
    elapsed = time.time() - st.session_state.started_at
    # 화면 표시는 정수 초(내림)로, 내부 판정은 0 이하에서 종료
    st.session_state.time_left = max(0, int(GAME_SEC - elapsed))

# ------------ 정보 영역 ------------
m1, m2, m3 = st.columns(3)
m1.metric("점수", st.session_state.score)
m2.metric("남은 시간(초)", st.session_state.time_left)
m3.metric("최고 점수", st.session_state.best)

progress = st.progress(
    int(100 * (GAME_SEC - st.session_state.time_left) / GAME_SEC)
    if st.session_state.running else 0
)

st.write("")  # spacer

# ------------ 클릭 버튼 ------------
disabled = not (st.session_state.running and st.session_state.time_left > 0)
clicked = st.button("CLICK!", type="secondary", use_container_width=True, disabled=disabled)
if clicked and not disabled:
    st.session_state.score += 1

# ------------ 종료 처리 ------------
if st.session_state.running and st.session_state.time_left <= 0:
    st.session_state.running = False
    st.session_state.best = max(st.session_state.best, st.session_state.score)
    st.success(f"게임 끝! 최종 점수: {st.session_state.score}")

# ------------ 자동 새로고침(게임 중에만) ------------
if st.session_state.running and st.session_state.time_left > 0:
    # 부드러운 타이머 표시를 위해 200ms 간격으로 리프레시
    st_autorefresh(interval=200, key="ticker")
