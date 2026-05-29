import streamlit as st

# ---------------------------------------------------------
# 1. 초기 상태 설정 (Session State)
# 화면이 새로고침되어도 데이터(잔액, 재고 등)가 날아가지 않게 유지합니다.
# ---------------------------------------------------------
if 'balance' not in st.session_state:
    st.session_state.balance = 0

if 'inventory' not in st.session_state:
    st.session_state.inventory = {
        "콜라": {"price": 1200, "stock": 5, "emoji": "🥤"},
        "사이다": {"price": 1100, "stock": 3, "emoji": "🍾"},
        "생수": {"price": 800, "stock": 10, "emoji": "💧"},
        "커피": {"price": 1500, "stock": 2, "emoji": "☕"},
        "과자": {"price": 2000, "stock": 4, "emoji": "🍪"}
    }

if 'message' not in st.session_state:
    st.session_state.message = "자판기에 오신 것을 환영합니다! 돈을 넣어주세요."

# ---------------------------------------------------------
# 2. UI 화면 구성 (상단: 돈 넣기 및 잔돈 반환)
# ---------------------------------------------------------
st.title("🤖 스마트 자판기")
st.markdown("---")

col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("💵 금액 투입")
    insert_amount = st.number_input("투입할 금액 (원):", min_value=0, step=100)
    
    if st.button("돈 넣기"):
        if insert_amount > 0:
            st.session_state.balance += insert_amount
            st.session_state.message = f"{insert_amount}원이 투입되었습니다. 짤랑~🪙"
            st.rerun() # 화면 새로고침

with col2:
    st.info(f"**현재 잔액:**\n### {st.session_state.balance:,} 원")
    
    if st.button("잔돈 반환"):
        if st.session_state.balance > 0:
            st.session_state.message = f"잔돈 {st.session_state.balance:,}원이 반환되었습니다. 감사합니다!"
            st.session_state.balance = 0
            st.rerun()
        else:
            st.session_state.message = "반환할 잔액이 없습니다."
            st.rerun()

st.markdown("---")

# ---------------------------------------------------------
# 3. 알림 메시지 영역
# ---------------------------------------------------------
if "부족" in st.session_state.message or "없습니다" in st.session_state.message:
    st.warning(st.session_state.message)
else:
    st.success(st.session_state.message)

# ---------------------------------------------------------
# 4. 상품 목록 및 구매 (하단: 아이템 진열)
# ---------------------------------------------------------
st.subheader("🛒 상품 선택")

# 상품 개수만큼 컬럼을 쪼개서 진열합니다.
items = list(st.session_state.inventory.keys())
cols = st.columns(len(items))

for idx, item in enumerate(items):
    info = st.session_state.inventory[item]
    
    with cols[idx]:
        # 이모지와 상품명 중앙 정렬
        st.markdown(f"<h1 style='text-align: center;'>{info['emoji']}</h1>", unsafe_allow_html=True)
        st.markdown(f"**{item}**")
        st.write(f"가격: {info['price']:,}원")
        st.write(f"재고: {info['stock']}개")
        
        # 구매 버튼 로직
        if info['stock'] > 0:
            if st.button("구매", key=f"buy_{item}"):
                if st.session_state.balance >= info['price']:
                    # 잔액 차감 및 재고 감소
                    st.session_state.balance -= info['price']
                    st.session_state.inventory[item]['stock'] -= 1
                    st.session_state.message = f"[{item}]을(를) 구매했습니다! 덜컹~ 🎉"
                    st.rerun()
                else:
                    st.session_state.message = f"잔액이 부족합니다. {info['price'] - st.session_state.balance}원이 더 필요해요!"
                    st.rerun()
        else:
            # 재고가 없으면 버튼을 비활성화(disabled) 시킵니다.
            st.button("품절", key=f"soldout_{item}", disabled=True)