import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib import rcParams
import arabic_reshaper
from bidi.algorithm import get_display

# استخدام الخط "Traditional Arabic"
rcParams['font.family'] = 'Traditional Arabic'  # تأكد من أنك قد قمت بتثبيت الخط بشكل صحيح
rcParams['axes.unicode_minus'] = False  # لتجنب مشكلة الرموز السلبية في الأرقام السالبة

# ===== إضافة اللوقو =====
st.image("logo.png.jpg", width=300)  # تصغير اللوقو ليظهر بشكل عرضي نحيف

# العنوان الرئيسي
st.title("📊 تقرير شهر AUG")

# ===== قائمة جانبية للتنقل =====
menu = ["التواصل", "المقابلات", "المقبولين", "المتقدمين الجدد على الفرص المطروحه في المنصه"]
choice = st.sidebar.radio("اختر القسم:", menu)

# ===== قسم التواصل =====
if choice == "التواصل":
    st.header("📱 التواصل على الواتس")
    col1, col2, col3 = st.columns(3)
    col1.metric("العدد الكلي للتواصل", 38)
    col2.metric("المتطوعين الغير متجاوبين ", 13)
    col3.metric("المتطوعين المرشحين", 10)

# ===== قسم المقابلات =====
elif choice == "المقابلات":
    st.header("🤝 المقابلات")

    data_meetings = {
        "النوع": ["حضوري", "زوم", "حضر", "اعتذر", "لم يحضر"],
        "العدد": [2, 7, 5, 2, 2]
    }
    df_meetings = pd.DataFrame(data_meetings)

    st.table(df_meetings)

    # رسم بياني
    fig, ax = plt.subplots(figsize=(8, 6))  # تحديد حجم الشكل
    ax.bar(df_meetings["النوع"], df_meetings["العدد"])

    # استخدام arabic_reshaper و get_display لضمان الكتابة من اليمين لليسار
    ax.set_xticklabels([get_display(arabic_reshaper.reshape(txt)) for txt in df_meetings["النوع"]], rotation=45, ha='right', fontsize=12)
    ax.set_xlabel('Type', fontsize=14, labelpad=15)  # تغيير النص إلى الإنجليزي هنا
    ax.set_ylabel('Count', fontsize=14, labelpad=15)  # تغيير النص إلى الإنجليزي هنا

    plt.tight_layout()  # لضبط المسافات بين النصوص والمخطط
    st.pyplot(fig)

# ===== قسم المقبولين =====
elif choice == "المقبولين":
    st.header("✅ المقبولين")

    data_accept = {
        "الحالة": ["العدد الكلي للمقبولين", "فتح فرصة تطوعيه", "المتطوع اعتذر", "بحث عن فرصةمناسبه "],
        "عدد": [4, 4, 0, 0]
    }
    df_accept = pd.DataFrame(data_accept)

    st.table(df_accept)

    # رسم بياني دائري مع إخفاء القيم صفرية
    fig, ax = plt.subplots(figsize=(6, 6))  # تحديد حجم الشكل

    # تصفية البيانات لإخفاء القيم صفرية
    data_accept_filtered = {key: value for key, value in zip(data_accept["الحالة"], data_accept["عدد"]) if value > 0}
    
    # رسم البياني الدائري
    ax.pie(list(data_accept_filtered.values()), labels=[get_display(arabic_reshaper.reshape(txt)) for txt in list(data_accept_filtered.keys())],
           autopct="%1.0f%%", startangle=90)

    ax.set_ylabel('', fontsize=0)  # إخفاء العنوان إن كان موجودًا
    st.pyplot(fig)

# ===== قسم المتقدمين =====
elif choice == "المتقدمين الجدد على الفرص المطروحه في المنصه":
    st.header("📝 المتقدمين على الفرص المطروحة في المنصه")

    data_apply = {
        "الحالة": ["مقبول", "مرفوض"],
        "عدد": [1, 18]
    }
    df_apply = pd.DataFrame(data_apply)

    st.table(df_apply)

    # رسم بياني
    fig, ax = plt.subplots(figsize=(8, 6))  # تحديد حجم الشكل
    ax.bar(df_apply["الحالة"], df_apply["عدد"])
    ax.set_xticklabels([get_display(arabic_reshaper.reshape(txt)) for txt in df_apply["الحالة"]], rotation=45, ha='right', fontsize=12)  # التدوير والتنسيق الصحيح
    ax.set_xlabel('Status', fontsize=14, labelpad=15)  # تغيير النص إلى الإنجليزي هنا
    ax.set_ylabel('Count', fontsize=14, labelpad=15)  # تغيير النص إلى الإنجليزي هنا
    plt.tight_layout()  # لضبط المسافات بين النصوص والمخطط
    st.pyplot(fig)

