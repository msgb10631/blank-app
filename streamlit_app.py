import streamlit as st

# 앱 제목 설정
st.title("🚚 배송비 계산기")
st.subheader("정기 회원 여부와 주문 금액을 입력하세요.")

# 구분선
st.markdown("---")

# 1. 사용자 입력 받기
# 정기 회원 여부를 라디오 버튼으로 선택 (y / n 대신 직관적인 한글로 변경)
is_member = st.radio("정기 회원 항목을 선택해 주세요:", ("정기 회원입니다", "일반 회원입니다"))

# 주문 금액 입력 (숫자만 입력 가능하도록 정수형 입력창 사용)
order_amount = st.number_input("주문 금액을 입력해 주세요 (원):", min_value=0, step=1000, value=0)

# 2. 버튼을 누르면 계산 시작
if st.button("총 결제금액 계산하기"):
    
    # 3. 배송비 조건문 처리
    if is_member == "정기 회원입니다":
        shipping_fee = 0
        st.success("🎉 정기 회원으로 배송비가 면제됩니다!")
    else:
        shipping_fee = 3000
        st.info("ℹ️ 일반 회원은 배송비 3,000원이 추가됩니다.")
        
    # 총 금액 계산
    total_price = order_amount + shipping_fee
    
    # 4. 결과 출력
    st.markdown("---")
    st.metric(label="최종 총 결제 금액", value=f"{total_price:,} 원")
