import streamlit as st

# ตั้งค่าเว็บไซต์
st.set_page_config(
    page_title="SWEET CAKE",
    page_icon="🍰",
    layout="centered"
)

# กำหนดราคาเค้ก
cakes = {
    "เค้กสตรอว์เบอร์รี": 69,
    "เค้กช็อกโกแลต": 59,
    "บลูเบอร์รีชีสเค้ก": 79,
    "เค้กชาเขียว": 65,
    "เค้กส้ม": 59
}

# สร้างตะกร้าสินค้า
if "cart" not in st.session_state:
    st.session_state.cart = {}

if "last_order" not in st.session_state:
    st.session_state.last_order = None

# ตกแต่งหัวเว็บไซต์
st.title("🍰 SWEET CAKE")
st.subheader("ร้านขายเค้กออนไลน์")
st.write("เลือกเค้กที่คุณชื่นชอบได้เลย!")
st.divider()

# แสดงรายการสินค้า
st.header("🍰 เมนูเค้กของเรา")

col1, col2 = st.columns(2)

with col1:
    st.info("🍓 เค้กสตรอว์เบอร์รี")
    st.write("ราคา 69 บาท")

    st.info("🍫 เค้กช็อกโกแลต")
    st.write("ราคา 59 บาท")

    st.info("🫐 บลูเบอร์รีชีสเค้ก")
    st.write("ราคา 79 บาท")

with col2:
    st.info("🍵 เค้กชาเขียว")
    st.write("ราคา 65 บาท")

    st.info("🍊 เค้กส้ม")
    st.write("ราคา 59 บาท")

st.divider()

# แบบฟอร์มสั่งซื้อ
st.header("🛒 สั่งซื้อสินค้า")

cake = st.selectbox(
    "เลือกประเภทเค้ก",
    list(cakes.keys())
)

quantity = st.number_input(
    "จำนวนเค้ก",
    min_value=1,
    max_value=20,
    value=1
)

# คำนวณราคา
price = cakes[cake]
total = price * quantity

st.write("ราคาต่อชิ้น:", price, "บาท")
st.subheader(f"ราคารวม: {total} บาท")

# ปุ่มเพิ่มสินค้า
if st.button("🛒 เพิ่มลงตะกร้า"):
    if cake in st.session_state.cart:
        st.session_state.cart[cake] += quantity
    else:
        st.session_state.cart[cake] = quantity

    st.success("เพิ่มสินค้าลงตะกร้าเรียบร้อยแล้ว!")

st.divider()

# แสดงตะกร้าสินค้า
st.header("🛍️ ตะกร้าสินค้า")

cart_total = 0

if st.session_state.cart:

    for item, qty in st.session_state.cart.items():
        subtotal = cakes[item] * qty
        cart_total += subtotal

        st.write(
            f"{item} จำนวน {qty} ชิ้น "
            f"= {subtotal} บาท"
        )

    st.subheader(f"ยอดรวมทั้งหมด: {cart_total} บาท")

    if st.button("ล้างตะกร้าสินค้า"):
        st.session_state.cart = {}
        st.rerun()

else:
    st.write("ยังไม่มีสินค้าในตะกร้า")

st.divider()

# แบบฟอร์มยืนยันคำสั่งซื้อ
st.header("📝 ยืนยันคำสั่งซื้อ")

name = st.text_input("ชื่อผู้สั่งซื้อ")
phone = st.text_input("เบอร์โทรศัพท์")

if st.button("✅ ยืนยันคำสั่งซื้อ"):

    if not st.session_state.cart:
        st.error("กรุณาเลือกสินค้าก่อน")

    elif name.strip() == "" or phone.strip() == "":
        st.error("กรุณากรอกข้อมูลให้ครบ")

    else:
        order_items = st.session_state.cart.copy()

        order_total = sum(
            cakes[item] * qty
            for item, qty in order_items.items()
        )

        st.session_state.last_order = {
            "name": name,
            "phone": phone,
            "items": order_items,
            "total": order_total
        }

        st.session_state.cart = {}

        st.success("🎉 สั่งซื้อสินค้าเรียบร้อยแล้ว!")

# แสดงสรุปคำสั่งซื้อ
if st.session_state.last_order:

    order = st.session_state.last_order

    st.divider()
    st.header("📋 สรุปคำสั่งซื้อ")

    st.write("ชื่อลูกค้า:", order["name"])
    st.write("เบอร์โทรศัพท์:", order["phone"])

    for item, qty in order["items"].items():
        st.write(
            f"- {item} จำนวน {qty} ชิ้น"
        )

    st.success(
        f"ยอดรวมทั้งหมด {order['total']} บาท"
    )

    st.caption("ขอบคุณที่ใช้บริการ SWEET CAKE ❤️")

st.divider()

st.caption("SWEET CAKE | Online Cake Shop")
