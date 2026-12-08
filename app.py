import streamlit as st


st.set_page_config(
    page_title="Werdrobe - Virtual Closet",
    page_icon="👗",
    layout="wide",
    initial_sidebar_state="expanded",
)

BEIGE = "#f7f3ed"
PINK = "#e8c4c4"
DARK_PINK = "#b88289"
BROWN = "#4a413d"
GREY = "#978b83"
LIGHT_PINK = "#f9ebe8"
GREEN = "#8fa48f"

CATEGORIES = ["All", "Tops", "Bottoms", "Dresses", "Shoes", "Accessories"]
CATEGORY_ICONS = {
    "Tops": "👚",
    "Bottoms": "👖",
    "Dresses": "👗",
    "Shoes": "👟",
    "Accessories": "👜",
}
NEW_ITEM_EXAMPLES = [
    ("Soft pink top", "Tops", "#deb4b7"),
    ("Wide-leg trousers", "Bottoms", "#a49d94"),
    ("Party dress", "Dresses", "#bea7be"),
    ("Everyday flats", "Shoes", "#c1b19c"),
    ("Mini shoulder bag", "Accessories", "#b1918b"),
]

INITIAL_CLOTHES = [
    {
        "code": "WD-001",
        "name": "Pink cardigan",
        "category": "Tops",
        "color": "#d5a5a5",
        "privacy": "Private",
    },
    {
        "code": "WD-002",
        "name": "Blue jeans",
        "category": "Bottoms",
        "color": "#778fa6",
        "privacy": "Private",
    },
    {
        "code": "WD-003",
        "name": "Cream tote bag",
        "category": "Accessories",
        "color": "#cab899",
        "privacy": "Public",
    },
    {
        "code": "WD-004",
        "name": "Lilac dress",
        "category": "Dresses",
        "color": "#c2b4ca",
        "privacy": "Private",
    },
    {
        "code": "WD-005",
        "name": "White sneakers",
        "category": "Shoes",
        "color": "#dcd8cf",
        "privacy": "Public",
    },
]

FRIENDS = [
    {
        "code": "FR-014",
        "name": "Linen shirt",
        "category": "Tops",
        "color": "#d7cab2",
        "owner": "Mia",
    },
    {
        "code": "FR-021",
        "name": "Mini black bag",
        "category": "Accessories",
        "color": "#585352",
        "owner": "Sofia",
    },
    {
        "code": "FR-032",
        "name": "Blue skirt",
        "category": "Bottoms",
        "color": "#97aec2",
        "owner": "Alex",
    },
]

st.markdown(
    f"""
    <style>
    .stApp {{ background-color: {BEIGE}; color: {BROWN}; }}
    [data-testid="stSidebar"] {{ background-color: #fffaf5; }}
    .wardrobe-label {{
        color: {DARK_PINK};
        font-size: 0.8rem;
        font-weight: 700;
        letter-spacing: 0.12em;
    }}
    .item-art {{
        align-items: center;
        border-radius: 0.75rem;
        display: flex;
        font-size: 3rem;
        height: 110px;
        justify-content: center;
        margin-bottom: 0.65rem;
    }}
    </style>
    """,
    unsafe_allow_html=True,
)


def initialize_session() -> None:
    if "clothes" not in st.session_state:
        st.session_state.clothes = [item.copy() for item in INITIAL_CLOTHES]
    if "requests" not in st.session_state:
        st.session_state.requests = []
    if "next_code" not in st.session_state:
        st.session_state.next_code = 6
    if "category_filter" not in st.session_state:
        st.session_state.category_filter = "All"
    if "notice" not in st.session_state:
        st.session_state.notice = "Welcome to your digital wardrobe!"


def add_item() -> None:
    code_number = st.session_state.next_code
    name, category, color = NEW_ITEM_EXAMPLES[
        (code_number - 6) % len(NEW_ITEM_EXAMPLES)
    ]
    code = f"WD-{code_number:03d}"
    st.session_state.clothes.append(
        {
            "code": code,
            "name": name,
            "category": category,
            "color": color,
            "privacy": "Private",
        }
    )
    st.session_state.next_code += 1
    st.session_state.notice = f"{name} added! Code: {code}"


def toggle_privacy(code: str) -> None:
    item = next(
        piece for piece in st.session_state.clothes if piece["code"] == code
    )
    item["privacy"] = "Public" if item["privacy"] == "Private" else "Private"
    st.session_state.notice = f"{item['name']} is now {item['privacy'].lower()}."


def render_item_card(item: dict[str, str], is_friend: bool = False) -> None:
    with st.container(border=True):
        st.markdown(
            f'<div class="item-art" style="background:{item["color"]}">'
            f'{CATEGORY_ICONS[item["category"]]}</div>',
            unsafe_allow_html=True,
        )
        st.markdown(f"**{item['name']}**")
        st.caption(item["category"])

        if is_friend:
            st.caption(f"Shared by {item['owner']} · {item['code']}")
            if st.button(
                "Request to borrow",
                key=f"request-{item['code']}",
                type="primary",
                use_container_width=True,
            ):
                st.session_state.requests.append(
                    {
                        "code": item["code"],
                        "name": item["name"],
                        "owner": item["owner"],
                    }
                )
                st.session_state.notice = "Borrowing request sent!"
                st.rerun()
        else:
            st.caption(item["code"])
            privacy_color = GREEN if item["privacy"] == "Public" else GREY
            st.markdown(
                f'<span style="color:{privacy_color}">● {item["privacy"]}</span>',
                unsafe_allow_html=True,
            )
            action = "Make public" if item["privacy"] == "Private" else "Make private"
            if st.button(
                action,
                key=f"privacy-{item['code']}",
                use_container_width=True,
            ):
                toggle_privacy(item["code"])
                st.rerun()


def render_closet() -> None:
    st.title("Your wardrobe")
    st.caption("A home for every piece you own.")
    st.subheader(f"{len(st.session_state.clothes)} pieces in your closet")
    st.write("Every item has its own unique identification code.")

    controls = st.columns([1, 1, 1, 1, 1, 1, 1.5])
    for column, category in zip(controls, CATEGORIES):
        if column.button(
            category,
            key=f"category-{category}",
            type="primary"
            if st.session_state.category_filter == category
            else "secondary",
            use_container_width=True,
        ):
            st.session_state.category_filter = category
            st.rerun()

    visible_items = [
        item
        for item in st.session_state.clothes
        if st.session_state.category_filter == "All"
        or item["category"] == st.session_state.category_filter
    ]
    for start in range(0, len(visible_items), 4):
        columns = st.columns(4)
        for column, item in zip(columns, visible_items[start : start + 4]):
            with column:
                render_item_card(item)

    st.divider()
    st.button(
        "+ Add a piece",
        key="add-piece",
        type="primary",
        on_click=add_item,
    )


def render_community() -> None:
    st.title("Community closet")
    st.caption("Discover pieces your friends are happy to share.")
    st.subheader("Friends' shared pieces")
    st.write("Request to borrow a piece, and your friend can respond.")

    columns = st.columns(3)
    for column, item in zip(columns, FRIENDS):
        with column:
            render_item_card(item, is_friend=True)


def render_borrowing() -> None:
    st.title("Borrowing requests")
    st.caption("Keep track of the pieces you have asked to borrow.")
    st.subheader(f"{len(st.session_state.requests)} requests sent")

    if not st.session_state.requests:
        st.info("No requests yet. Visit the Community page to borrow a friend's item.")
        return

    for request in st.session_state.requests:
        with st.container(border=True):
            item_column, status_column = st.columns([4, 1])
            item_column.write(
                f"**{request['name']}** from {request['owner']} "
                f"({request['code']})"
            )
            status_column.markdown(
                f"<span style='color:{DARK_PINK}'>PENDING</span>",
                unsafe_allow_html=True,
            )


def main() -> None:
    initialize_session()

    with st.sidebar:
        st.markdown('<p class="wardrobe-label">WERDROBE</p>', unsafe_allow_html=True)
        st.caption("YOUR DIGITAL CLOSET")
        page = st.radio(
            "Navigate",
            ["Closet", "Community", "Borrowing"],
            label_visibility="collapsed",
        )
        st.divider()
        st.caption("A little reminder")
        st.write("Wear what you love.")

    if "notice" in st.session_state:
        st.toast(st.session_state.pop("notice"))

    if page == "Closet":
        render_closet()
    elif page == "Community":
        render_community()
    else:
        render_borrowing()


if __name__ == "__main__":
    main()
