import streamlit as st
import streamlit.components.v1 as components

# إعدادات الصفحة الأساسية
st.set_page_config(
    page_title="بي سي تاك - المساعد الذكي",
    page_icon="⚡",
    layout="wide"
)

# تنسيق مخصص يحافظ على استقرار الشريط الجانبي والتبويبات مع دعم العربية
st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(135deg, #0b0f19 0%, #111827 100%);
        color: #f3f4f6;
    }
    .block-container {
        direction: rtl;
        text-align: right;
    }
    .stTabs [data-baseweb="tab-list"] {
        gap: 6px;
        background-color: rgba(17, 24, 39, 0.9);
        padding: 8px;
        border-radius: 12px;
        border: 1px solid rgba(55, 65, 81, 0.5);
        flex-wrap: wrap;
        direction: rtl;
    }
    .stTabs [data-baseweb="tab"] {
        background-color: #1f2937;
        border-radius: 8px;
        padding: 8px 14px;
        color: #9ca3af;
        font-weight: 700;
        font-size: 13px;
        border: 1px solid transparent;
        transition: all 0.3s ease;
    }
    .stTabs [data-baseweb="tab"]:hover {
        background-color: #374151;
        color: #ffffff;
    }
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #3b82f6 0%, #1d4ed8 100%) !important;
        color: #ffffff !important;
        border: 1px solid #60a5fa !important;
        box-shadow: 0 4px 12px rgba(59, 130, 246, 0.4);
    }
    .cyber-card {
        background: linear-gradient(145deg, #161e2e 0%, #0f172a 100%);
        border: 1px solid #3b82f6;
        padding: 20px;
        border-radius: 16px;
        text-align: center;
        box-shadow: 0 8px 24px rgba(0, 0, 0, 0.5);
        margin-bottom: 20px;
        direction: rtl;
    }
    .metric-card {
        background: rgba(31, 41, 55, 0.6);
        border: 1px solid rgba(59, 130, 246, 0.3);
        padding: 15px;
        border-radius: 12px;
        text-align: center;
        direction: rtl;
    }
    .stButton>button {
        background: linear-gradient(135deg, #10b981 0%, #059669 100%);
        color: white;
        font-weight: bold;
        border-radius: 10px;
        padding: 10px 24px;
        border: none;
        box-shadow: 0 4px 12px rgba(16, 185, 129, 0.3);
        transition: all 0.3s ease;
    }
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 16px rgba(16, 185, 129, 0.5);
    }
    [data-testid="stSidebar"] {
        background-color: #0d1322;
        border-right: 1px solid #1f2937;
        min-width: 260px !important;
        max-width: 85vw !important;
    }
    [data-testid="stSidebar"] * {
        direction: rtl;
        text-align: right;
        writing-mode: horizontal-tb !important;
        white-space: normal !important;
    }
    table {
        direction: rtl;
        text-align: right;
        width: 100%;
    }
    th, td {
        text-align: right !important;
    }
    </style>
""", unsafe_allow_html=True)

# الشريط الجانبي
with st.sidebar:
    st.markdown("### ⚙️ لوحة التحكم")
    st.info("نظام إدارة ورش الصيانة وتشخيص أعطال الحاسوب الهندسي.")
    st.markdown("---")
    st.markdown("👨‍💻 **المطور:** منتظر ثامر يوسف")
    st.markdown("🏫 **التخصص:** تجميع وصيانة الحاسوب")
    st.markdown("📚 **المؤسسة:** إعدادية المثنى المهنية المسائية")
    st.markdown("---")
    st.caption("الإصدار: 17.1 (النسخة العربية المستقرة)")

# تبويبات التنقل الرئيسية
tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    "🚀 الرئيسية", 
    "🛠️ تشخيص الأعطال", 
    "📋 تذاكر الورشة", 
    "📦 قطع الغيار", 
    "💡 الملاحظات والاقتراحات",
    "⚡ السلامة الكهربائية (ESD)"
])

# --- 1. الرئيسية ---
with tab1:
    st.title("⚡ منصة بي سي تاك (PC TechAssist)")
    st.subheader("نظام إدارة ورش الصيانة وتشخيص الأعطال العتادية والبرمجية بالذكاء الاصطناعي")
    
    st.markdown("""
    <div class="cyber-card">
        <h3 style="color: #93c5fd; margin-bottom: 10px;">🚀 تصميم وتطوير</h3>
        <h1 style="color: #60a5fa; text-shadow: 0 0 15px rgba(96, 165, 250, 0.5); margin: 10px 0;">
            منتظر ثامر يوسف <span style="color: #cbd5e1; font-size: 0.55em; font-weight: 600;">— إعدادية المثنى المهنية المسائية</span>
        </h1>
        <p style="color: #9ca3af; font-size: 1.1em;"><b>التخصص:</b> تجميع وصيانة الحاسوب (المرحلة الأولى) | بغداد</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("### 📊 نظرة عامة على أداء الورشة (إحصائيات مباشرة)")
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown('<div class="metric-card"><h4 style="color:#60a5fa; margin:0;">أجهزة قيد الصيانة</h4><h2 style="color:white; margin:10px 0 0 0;">8</h2></div>', unsafe_allow_html=True)
    with col2:
        st.markdown('<div class="metric-card"><h4 style="color:#34d399; margin:0;">تذاكر مكتملة</h4><h2 style="color:white; margin:10px 0 0 0;">42</h2></div>', unsafe_allow_html=True)
    with col3:
        st.markdown('<div class="metric-card"><h4 style="color:#fbbf24; margin:0;">نسبة النجاح</h4><h2 style="color:white; margin:10px 0 0 0;">98.5%</h2></div>', unsafe_allow_html=True)
    with col4:
        st.markdown('<div class="metric-card"><h4 style="color:#f87171; margin:0;">قطع أوشكت على النفاد</h4><h2 style="color:white; margin:10px 0 0 0;">2</h2></div>', unsafe_allow_html=True)

# --- 2. تشخيص الأعطال المباشر ---
with tab2:
    st.header("🛠️ محطة التشخيص الهندسي المتقدم للأعطال")
    st.write("اختر القطعة المستهدفة والعَرَض الظاهر للحصول على خطوات فحص ومعالجة فورية:")
    
    col1, col2 = st.columns(2)
    with col1:
        component = st.selectbox(
            "اختر القطعة العتادية المستهدفة:",
            [
                "الذاكرة العشوائية (RAM)",
                "المعالج (CPU) ومبرد الحرارة",
                "وحدة تزويد الطاقة (PSU)",
                "بطاقة الرسوميات (GPU)",
                "اللوحة الأم (Motherboard)",
                "وحدات التخزين (HDD / SSD)",
                "بطارية النظام وإعدادات (CMOS / BIOS)"
            ]
        )
    with col2:
        symptom = st.selectbox(
            "المشكلة أو العَرَض الظاهر:",
            [
                "عدم الإقلاع أو سماع صفارات إنذار (POST Beeps)",
                "فقدان كامل للطاقة وعدم دوران المراوح",
                "ارتفاع مفاجئ في الحرارة وإيقاف تشغيل تلقائي",
                "شاشة سوداء مع عدم وجود إشارة عرض",
                "فشل نظام التشغيل في التعرف على وحدة التخزين",
                "إعادة تشغيل عشوائية ومتكررة للنظام",
                "ظهور شاشة الموت الزرقاء (BSOD) عند بدء التشغيل"
            ]
        )

    if st.button("🚀 تشغيل التشخيص الهندسي الفوري"):
        if "RAM" in component:
            steps = "1. **إخراج شرائح الذاكرة:** افصل الطاقة بالكامل وفك شرائح الرام (RAM) بحذر من منافذها.<br>2. **تنظيف الأسنان الذهبية:** نظّف نقاط التلامس الذهبية برفق باستخدام ممحاة ناعمة لإزالة الأكسدة.<br>3. **إعادة التثبيت:** أعد تركيب الشرائح في منافذ بديلة وتأكد من سماع صوت إحكام القفل."
        elif "CPU" in component:
            steps = "1. **توصيل مروحة المعالج:** تأكد من تثبيت كابل المروحة في منفذ `CPU_FAN` ودورانها بحرية.<br>2. **فحص المعجون الحراري:** افحص المعجون الحراري بين المعالج والمشتت؛ نظّفه وأعد وضعه إذا كان جافاً.<br>3. **تثبيت المشتت:** تأكد من توزيع الضغط بشكل متساوٍ على سطح المعالج."
        elif "PSU" in component:
            steps = "1. **كابلات الطاقة الرئيسية:** افحص كابل الكهرباء وتأكد من إحكام توصيل كابل 24-pin ATX وكابل 8-pin EPS.<br>2. **أسلاك اللوحة الأمامية:** تحقق من توصيل أسلاك زر التشغيل في منافذ `F_PANEL` باللوحة الأم.<br>3. **مصدر الكهرباء:** اختبر المقبس الجداري ومنظم الجهد ومفتاح تشغيل مزود الطاقة."
        elif "HDD" in component or "SSD" in component:
            steps = "1. **كابلات البيانات والطاقة:** تأكد من إحكام توصيل كابلات SATA للبيانات والطاقة (أو تثبيت قرص M.2 NVMe).<br>2. **التعرف في BIOS:** ادخل إلى إعدادات BIOS/UEFI وتأكد من ظهور القرص في اللوحة الأم.<br>3. **فحص القطاعات التالفة:** استخدم أدوات فحص حالة القرص (S.M.A.R.T.) للتأكد من سلامته."
        elif "CMOS" in component or "BIOS" in component:
            steps = "1. **فحص جهد البطارية:** قِس جهد بطارية CR2032 بجهاز القياس (الملتيميتر)؛ يجب أن يكون قريباً من 3.0 فولت.<br>2. **إعادة ضبط BIOS:** أخرج البطارية لمدة دقيقتين أو استخدم جمبر `CLR_CMOS` لمسح الإعدادات الخاطئة.<br>3. **تحديث النظام الأساسي:** تحقق مما إذا كان هناك تحديث ضروري للـ BIOS لحل تعارض العتاد."
        else:
            steps = "1. **الفحص البصري الكامل:** افحص كابلات الشاشة (HDMI/DP) وتأكد من تثبيت كارت الشاشة جيداً في منفذ PCIe.<br>2. **مراقبة الحرارة:** راقب درجات حرارة القطع تحت الضغط لاستبعاد الاختناق الحراري.<br>3. **فحص التماس الكهربائي:** تأكد من وجود قواعد التثبيت (Standoffs) بشكل صحيح أسفل اللوحة الأم لمنع أي قصر كهربائي."

        st.markdown(f"""
            <div style="background: rgba(16, 185, 129, 0.1); border: 1px solid #10b981; padding: 20px; border-radius: 12px; margin-top: 15px; direction: rtl; text-align: right;">
            <h3 style="color: #34d399; margin-top: 0;">✅ نتائج التشخيص الميداني لـ ({component} — العَرَض: {symptom}):</h3>
            <div>{steps}</div>
            </div>
        """, unsafe_allow_html=True)
        st.balloons()

# --- 3. إدارة تذاكر الورشة ---
with tab3:
    st.header("📋 أوامر عمل الصيانة والإصلاح (تذاكر الورشة)")
    st.write("متابعة الأجهزة الواردة وحالات الإصلاح النشطة داخل الورشة:")
    
    st.markdown("""
| رقم التذكرة | اسم العميل | نوع الجهاز | العطل المبلغ عنه | الحالة الحالية | الفني المسؤول |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **#WRK-101** | أحمد علي | حاسوب محمول HP ProBook | لا يعمل ولا يقلع | 🔄 قيد الفحص | منتظر ثامر |
| **#WRK-102** | كرار محمد | حاسوب مكتبي مجمّع | شاشة سوداء مع صفارات إنذار | ⏳ بانتظار قطع غيار | فني الورشة |
| **#WRK-103** | مصطفى حسن | حاسوب مكتبي Dell OptiPlex | إعادة تشغيل عشوائية متكررة | ✅ تم الإصلاح | منتظر ثامر |
    """)

# --- 4. مخزون قطع الغيار ---
with tab4:
    st.header("📦 إدارة مخزون قطع الغيار")
    st.write("مراقبة المكونات العتادية والمواد الاستهلاكية المتوفرة في الورشة:")
    
    st.markdown("""
| قطعة الغيار / المكون | الفئة | الكمية المتوفرة | حد التنبيه الأدنى | الحالة |
| :--- | :--- | :--- | :--- | :--- |
| **معجون حراري Arctic MX-4** | مواد استهلاكية | 15 | 5 | 🟢 متوفر |
| **شرائح ذاكرة 8GB DDR4 RAM** | مكونات داخلية | 6 | 2 | 🟢 متوفر |
| **مزود طاقة 500W (PSU)** | الطاقة | 2 | 3 | ⚠️ كمية منخفضة |
| **بطاريات CR2032 CMOS** | صيانة عامة | 25 | 10 | 🟢 متوفر |
    """)

# --- 5. الملاحظات والاقتراحات ---
with tab5:
    st.header("💡 الإبلاغ عن مشكلة أو تقديم اقتراح")
    st.write("اكتب ملاحظتك أو بلّغ عن مشكلة عتادية جديدة لإرسالها مباشرة إلى المطور:")

    components.html("""
    <!DOCTYPE html>
    <html lang="ar" dir="rtl">
    <head>
        <meta charset="UTF-8">
        <style>
            body {
                background-color: transparent;
                color: #f3f4f6;
                font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Tahoma, Arial, sans-serif;
                margin: 0;
                padding: 5px;
                direction: rtl;
                text-align: right;
            }
            .form-group {
                margin-bottom: 12px;
            }
            label {
                display: block;
                margin-bottom: 5px;
                font-weight: bold;
                color: #f3f4f6;
                font-size: 14px;
            }
            input, textarea {
                width: 100%;
                padding: 10px;
                border-radius: 8px;
                border: 1px solid #374151;
                background: #1f2937;
                color: white;
                box-sizing: border-box;
                font-size: 14px;
                direction: rtl;
                text-align: right;
            }
            button {
                background: linear-gradient(135deg, #10b981 0%, #059669 100%);
                color: white;
                font-weight: bold;
                padding: 12px 24px;
                border: none;
                border-radius: 10px;
                cursor: pointer;
                width: 100%;
                font-size: 15px;
                box-shadow: 0 4px 12px rgba(16, 185, 129, 0.3);
            }
            button:hover {
                opacity: 0.95;
            }
        </style>
    </head>
    <body>
        <form action="https://formsubmit.co/ailailv2005@gmail.com" method="POST">
            <input type="hidden" name="_subject" value="رسالة جديدة من ورشة بي سي تاك!">
            <input type="hidden" name="_captcha" value="false">
            
            <div class="form-group">
                <label>👤 الاسم الكامل:</label>
                <input type="text" name="name" required placeholder="أدخل اسمك هنا...">
            </div>
            
            <div class="form-group">
                <label>📧 البريد الإلكتروني:</label>
                <input type="email" name="email" required placeholder="example@gmail.com" style="direction: ltr; text-align: right;">
            </div>
            
            <div class="form-group">
                <label>✍️ تفاصيل الاقتراح أو المشكلة:</label>
                <textarea name="message" required rows="3" placeholder="اكتب اقتراحك أو وصف المشكلة العتادية هنا..."></textarea>
            </div>
            
            <button type="submit">📤 إرسال إلى المطور</button>
        </form>
    </body>
    </html>
    """, height=340)

# --- 6. السلامة الكهربائية ---
with tab6:
    st.header("⚡ إجراءات السلامة من التفريغ الكهروستاتيكي (ESD)")
    st.markdown("""
    <div style="background: rgba(239, 68, 68, 0.1); border: 1px solid #ef4444; padding: 20px; border-radius: 12px; color: #fca5a5; direction: rtl; text-align: right;">
    <h3>⚠️ إرشادات السلامة الهندسية الحرجة لحماية القطع:</h3>
    <ol>
        <li><b>التأريض والتفريغ:</b> احرص دائماً على ارتداء سوار التأريض (ESD Wrist Strap) أو لمس سطح معدني مؤرض غير مطلي قبل التعامل مع اللوحات الإلكترونية الحساسة.</li>
        <li><b>فصل الطاقة بالكامل:</b> افصل كابل الكهرباء الرئيسي من المقبس الجداري وفرّغ الشحنات المتبقية في المكثفات قبل فتح صندوق الحاسوب.</li>
        <li><b>الأدوات المعزولة ومساحة العمل:</b> استخدم مفكات معزولة واعمل على بساط مضاد للكهرباء الساكنة؛ وتجنب السجاد أو الأقمشة التي تولّد شحنات كهربائية ساكنة.</li>
    </ol>
    </div>
    """, unsafe_allow_html=True)
