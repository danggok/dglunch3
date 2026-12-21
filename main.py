st.set_page_config(
    page_title="두근두근 급식실",
    page_icon="🍱",
    layout="centered",)
st.title("🍱 두근두근 급식실")
st.subheader("12월 21일(월) 점심 메뉴")
st.caption("마음에 드는 메뉴의 하트 버튼을 눌러 투표해 보세요!")

menus = [
    "추가밥",
    "영양닭죽",
    "돈육메추리알조림",
    "오징어초무침",
    "동치미",
    "군고구마",
    "흰우유",
]

if "heart_counts" not in st.session_state:
    st.session_state.heart_counts = {menu: 0 for menu in menus}

st.divider()

for idx, menu in enumerate(menus):
    col_menu, col_button = st.columns([3, 1], vertical_alignment="center")

    with col_menu:
        st.markdown(f"**{menu}**")

    with col_button:
        current_count = st.session_state.heart_counts[menu]

        clicked = st.button(
            f"❤️ {current_count}",
            key=f"heart_btn_{idx}_{menu}",
            use_container_width=True,
        )
        if clicked:
            st.session_state.heart_counts[menu] += 1
            st.rerun()
