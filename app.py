import streamlit as st
import math

# 1. إعداد عنوان الموقع
st.title("آلة حاسبة لمساحة ومحيط الدائرة")
st.markdown("---")

# 2. إنشاء مربع إدخال رقمي للمستخدم
# (هنا يدخل المستخدم قيمة نصف القطر)
# min_value=0.0 يمنع إدخال قيمة سالبة لنصف القطر
radius = st.number_input(
    "الرجاء إدخال قيمة نصف قطر الدائرة (Radius):",
    min_value=0.0,
    step=0.1  # يسمح بزيادة القيمة بمقدار 0.1 في كل مرة
)

# 3. إنشاء زر لتشغيل الحسابات
if st.button("احسب النتائج"):
    if radius <= 0:
        # رسالة تحذير إذا كانت القيمة صفر أو أقل
        st.warning("الرجاء إدخال قيمة موجبة أكبر من الصفر لنصف القطر.")
    else:
        # إجراء الحسابات
        # نستخدم math.pi لضمان دقة قيمة باي (ط)
        area = math.pi * (radius ** 2)
        circumference = 2 * math.pi * radius

        # 4. عرض النتائج في واجهة المستخدم
        st.success("تم حساب النتائج بنجاح!")
        st.subheader("النتائج:")
        st.write(f"المساحة (Area): **{area:.2f}**")
        st.write(f"المحيط (Circumference): **{circumference:.2f}**")
