import requests
import streamlit as st

# إعدادات الصفحة الأساسية
st.set_page_config(
    page_title="بي سي تاك - المساعد الذكي",
    page_icon="⚡",
    layout="wide"
)

# بانر تحذير عصري (تحت التجربة والصيانة) في أعلى الواجهة
st.markdown("""
    <style>
        .maintenance-banner {
            position: relative;
            background: linear-gradient(135deg, rgba(168, 85, 247, 0.16), rgba(245, 158, 11, 0.16));
            border: 1px solid rgba(251, 191, 36, 0.55);
            border-right: 5px solid #f59e0b;
            border-radius: 14px;
            padding: 16px 20px;
            margin: 8px 0 20px 0;
            box-shadow: 0 10px 28px rgba(0, 0, 0, 0.28);
            color: #fef3c7;
            direction: rtl;
            text-align: right;
            width: 100%;
            max-width: 100%;
            box-sizing: border-box;
            overflow-wrap: break-word;
        }
        .maintenance-header {
            display: flex;
            align-items: center;
            flex-wrap: wrap;
            gap: 10px;
            font-weight: 700;
            font-size: 1.05rem;
            color: #fde68a;
            margin-bottom: 6px;
        }
        .maintenance-badge {
            background: rgba(245, 158, 11, 0.22);
            border: 1px solid rgba(253, 230, 138, 0.45);
            color: #fef08a;
            font-size: 0.78rem;
            padding: 2px 10px;
            border-radius: 999px;
            font-weight: 600;
        }
        .maintenance-text {
            margin: 0;
            font-size: 0.95rem;
            line-height: 1.65;
            color: #f3f4f6;
        }
    </style>

    <div class="maintenance-banner" role="alert">
        <div class="maintenance-header">
            <span>⚠️ تنبيه الصيانة والتجربة</span>
            <span class="maintenance-badge">BETA / MAINTENANCE</span>
        </div>
        <p class="maintenance-text">
            هذا الموقع حالياً <strong>تحت التجربة والصيانة</strong>، وقد تتغير بعض المزايا أو تظهر أخطاء مؤقتة أثناء التطوير.
        </p>
    </div>
""", unsafe_allow_html=True)

# تنسيق مخصص يدعم العربية مع منع التمدد الأفقي وتبويبات من اليسار إلى اليمين بدون قص
st.markdown("""
    <style>
    html,
    body,
    .stApp,
    [data-testid="stAppViewContainer"],
    .main,
    .block-container {
        width: 100% !important;
        max-width: 100% !important;
        overflow-x: hidden !important;
        box-sizing: border-box !important;
    }
    .stApp {
        background: linear-gradient(135deg, #0b0f19 0%, #111827 100%);
        color: #f3f4f6;
    }
    .block-container {
        direction: rtl;
        text-align: right;
    }

    /* إخفاء أيقونات الروابط (🔗) التلقائية بجانب العناوين والنصوص */
    a.header-anchor,
    [data-testid="stHeaderActionElements"],
    .stMarkdown a[href^="#"] {
        display: none !important;
        visibility: hidden !important;
    }

    /* التبويبات تبدأ من اليسار حرفياً بدون قص أو تداخل أو خط سفلي زائد */
    [data-testid="stTabs"] {
        width: 100% !important;
        max-width: 100% !important;
        overflow: hidden !important;
    }
    .stTabs [data-baseweb="tab-list"] {
        direction: ltr !important;
        justify-content: flex-start !important;
        align-items: center !important;
        flex-wrap: nowrap !important;
        width: 100% !important;
        max-width: 100% !important;
        overflow-x: auto !important;
        overflow-y: hidden !important;
        -webkit-overflow-scrolling: touch;
        gap: 8px !important;
        background-color: rgba(17, 24, 39, 0.92);
        padding: 8px 12px !important;
        border-radius: 12px;
        border: 1px solid rgba(55, 65, 81, 0.6);
        border-bottom: none !important;
        box-shadow: none !important;
        scrollbar-width: none;
        scroll-padding-left: 12px;
    }
    .stTabs [data-baseweb="tab-list"]::-webkit-scrollbar {
        display: none;
    }
    .stTabs [data-baseweb="tab-highlight"],
    .stTabs [data-baseweb="tab-border"],
    .stTabs [data-baseweb="tab"]::after,
    .stTabs [data-baseweb="tab"]::before,
    [data-testid="stTabs"] [data-testid="scroll-button"],
    [data-testid="stTabs"] button[kind="header"],
    [data-testid="stTabs"] button[aria-label*="scroll"] {
        display: none !important;
        content: none !important;
    }
    .stTabs [data-baseweb="tab"] {
        direction: rtl !important;
        unicode-bidi: isolate;
        flex: 0 0 auto !important;
        min-width: fit-content !important;
        white-space: nowrap !important;
        display: inline-flex !important;
        align-items: center !important;
        gap: 6px !important;
        background-color: #1f2937;
        border-radius: 8px;
        padding: 8px 14px !important;
        margin: 0 !important;
        color: #9ca3af;
        font-weight: 700;
        font-size: 13px;
        border: 1px solid transparent !important;
        box-shadow: none !important;
        box-sizing: border-box;
        scroll-margin-left: 12px;
    }
    .stTabs [data-baseweb="tab"] p,
    .stTabs [data-baseweb="tab"] span {
        margin: 0 !important;
        line-height: 1.2 !important;
        white-space: nowrap !important;
    }
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #3b82f6 0%, #1d4ed8 100%) !important;
        color: #ffffff !important;
        border: 1px solid #60a5fa !important;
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
        width: 100%;
        max-width: 100%;
        box-sizing: border-box;
        overflow-wrap: break-word;
    }

    .stButton>button, .stFormSubmitButton>button {
        background: linear-gradient(135deg, #10b981 0%, #059669 100%);
        color: white;
        font-weight: bold;
        border-radius: 10px;
        padding: 10px 24px;
        border: none;
        width: 100%;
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
    }
    </style>
""", unsafe_allow_html=True)

# الشريط الجانبي
with st.sidebar:
    st.markdown("### ⚙️ لوحة التحكم")
    st.info("نظام تشخيص أعطال الحاسوب الهندسي ومساعدة الطلبة.")
    st.markdown("---")
    st.markdown("👨‍💻 **المطور:** منتظر ثامر يوسف")
    st.markdown("🏫 **التخصص:** تجميع وصيانة الحاسوب")
    st.markdown("📚 **المؤسسة:** إعدادية المثنى المهنية المسائية")
    st.markdown("---")
    st.caption("الإصدار: 17.5 (Web3Forms)")

# تبويبات التنقل الرئيسية
tab1, tab2, tab3, tab4 = st.tabs([
    "🚀 الرئيسية",
    "🛠️ تشخيص الأعطال",
    "💡 الملاحظات والاقتراحات",
    "⚡ السلامة الكهربائية (ESD)"
])

# --- 1. الرئيسية ---
with tab1:
    st.markdown(
        '<h1 style="margin-bottom: 6px; font-size: clamp(1.5rem, 5vw, 2.5rem);">⚡ منصة بي سي تاك <span dir="ltr" style="unicode-bidi: isolate;">(PC TechAssist)</span></h1>',
        unsafe_allow_html=True,
    )
    st.subheader("نظام إدارة ورش الصيانة وتشخيص الأعطال العتادية والبرمجية")

    st.markdown("""
    <div class="cyber-card">
        <h3 style="color: #93c5fd; margin-bottom: 10px;">🚀 تصميم وتطوير</h3>
        <h2 style="color: #60a5fa; text-shadow: 0 0 15px rgba(96, 165, 250, 0.5); margin: 10px 0;">
            منتظر ثامر يوسف <span style="color: #cbd5e1; font-size: 0.7em; font-weight: 600;">— إعدادية المثنى المهنية المسائية</span>
        </h2>
        <p style="color: #9ca3af; font-size: 1.05em;"><b>التخصص:</b> تجميع وصيانة الحاسوب (المرحلة الأولى) | بغداد</p>
    </div>
    """, unsafe_allow_html=True)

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
            steps = "1. <b>إخراج شرائح الذاكرة:</b> افصل الطاقة بالكامل وفك شرائح الرام (RAM) بحذر من منافذها.<br>2. <b>تنظيف الأسنان الذهبية:</b> نظّف نقاط التلامس الذهبية برفق باستخدام ممحاة ناعمة لإزالة الأكسدة.<br>3. <b>إعادة التثبيت:</b> أعد تركيب الشرائح في منافذ بديلة وتأكد من سماع صوت إحكام القفل."
        elif "CPU" in component:
            steps = "1. <b>توصيل مروحة المعالج:</b> تأكد من تثبيت كابل المروحة في منفذ <code>CPU_FAN</code> ودورانها بحرية.<br>2. <b>فحص المعجون الحراري:</b> افحص المعجون الحراري بين المعالج والمشتت؛ نظّفه وأعد وضعه إذا كان جافاً.<br>3. <b>تثبيت المشتت:</b> تأكد من توزيع الضغط بشكل متساوٍ على سطح المعالج."
        elif "PSU" in component:
            steps = "1. <b>كابلات الطاقة الرئيسية:</b> افحص كابل الكهرباء وتأكد من إحكام توصيل كابل 24-pin ATX وكابل 8-pin EPS.<br>2. <b>أسلاك اللوحة الأمامية:</b> تحقق من توصيل أسلاك زر التشغيل في منافذ <code>F_PANEL</code> باللوحة الأم.<br>3. <b>مصدر الكهرباء:</b> اختبر المقبس الجداري ومنظم الجهد ومفتاح تشغيل مزود الطاقة."
        elif "HDD" in component or "SSD" in component:
            steps = "1. <b>كابلات البيانات والطاقة:</b> تأكد من إحكام توصيل كابلات SATA للبيانات والطاقة (أو تثبيت قرص M.2 NVMe).<br>2. <b>التعرف في BIOS:</b> ادخل إلى إعدادات BIOS/UEFI وتأكد من ظهور القرص في اللوحة الأم.<br>3. <b>فحص القطاعات التالفة:</b> استخدم أدوات فحص حالة القرص (S.M.A.R.T.) للتأكد من سلامته."
        elif "CMOS" in component or "BIOS" in component:
            steps = "1. <b>فحص جهد البطارية:</b> قِس جهد بطارية CR2032 بجهاز القياس (الملتيميتر)؛ يجب أن يكون قريباً من 3.0 فولت.<br>2. <b>إعادة ضبط BIOS:</b> أخرج البطارية لمدة دقيقتين أو استخدم جمبر <code>CLR_CMOS</code> لمسح الإعدادات الخاطئة.<br>3. <b>تحديث النظام الأساسي:</b> تحقق مما إذا كان هناك تحديث ضروري للـ BIOS لحل تعارض العتاد."
        else:
            steps = "1. <b>الفحص البصري الكامل:</b> افحص كابلات الشاشة (HDMI/DP) وتأكد من تثبيت كارت الشاشة جيداً في منفذ PCIe.<br>2. <b>مراقبة الحرارة:</b> راقب درجات حرارة القطع تحت الضغط لاستبعاد الاختناق الحراري.<br>3. <b>فحص التماس الكهربائي:</b> تأكد من وجود قواعد التثبيت (Standoffs) بشكل صحيح أسفل اللوحة الأم لمنع أي قصر كهربائي."

        st.markdown(f"""
            <div style="background: rgba(16, 185, 129, 0.12); border: 1px solid #10b981; padding: 20px; border-radius: 12px; margin-top: 15px; direction: rtl; text-align: right;">
                <h3 style="color: #34d399; margin-top: 0;">✅ نتائج التشخيص الميداني لـ ({component} — العَرَض: {symptom}):</h3>
                <div>{steps}</div>
            </div>
        """, unsafe_allow_html=True)
        st.balloons()

# --- 3. الملاحظات والاقتراحات (Web3Forms) ---
with tab3:
    st.header("💡 الإبلاغ عن مشكلة أو تقديم اقتراح")
    st.write("أرسل ملاحظتك أو اقترح عطلًا جديدًا ليصل مباشرة إلى بريد المطور:")

    access_key = st.secrets.get("WEB3FORMS_ACCESS_KEY", "")

    with st.form("web3forms_contact", clear_on_submit=True):
        name = st.text_input("👤 الاسم الكامل", placeholder="مثال: منتظر ثامر")
        email = st.text_input("📧 البريد الإلكتروني", placeholder="example@gmail.com")
        message = st.text_area("✍️ تفاصيل الاقتراح أو المشكلة", height=120, placeholder="اكتب وصف العطل أو الاقتراح...")
        submitted = st.form_submit_button("📤 إرسال الملاحظة إلى المطور")

    if submitted:
        if not name.strip() or not message.strip():
            st.warning("يرجى إدخال الاسم وتفاصيل الملاحظة.")
        elif not access_key:
            st.error("أضف `WEB3FORMS_ACCESS_KEY` في Streamlit Secrets (من موقع web3forms.com مربوط على ailailv2005@gmail.com).")
        else:
            payload = {
                "access_key": access_key,
                "subject": "رسالة جديدة من منصة بي سي تاك (PC TechAssist)",
                "from_name": name.strip(),
                "email": email.strip() or "no-reply@pctechassist.local",
                "message": message.strip(),
            }
            try:
                res = requests.post("https://api.web3forms.com/submit", json=payload, timeout=15)
                data = res.json() if res.content else {}
                if res.status_code == 200 and data.get("success"):
                    st.success("✅ تم إرسال رسالتك بنجاح إلى بريد المطور.")
                else:
                    st.error(f"تعذر الإرسال: {data.get('message', res.status_code)}")
            except Exception as e:
                st.error(f"حدث خطأ أثناء الاتصال بالخدمة: {e}")

# --- 4. السلامة الكهربائية ---
with tab4:
    st.header("⚡ إجراءات السلامة من التفريغ الكهروستاتيكي (ESD)")
    st.markdown("""
    <div style="background: rgba(239, 68, 68, 0.12); border: 1px solid #ef4444; padding: 20px; border-radius: 12px; color: #fca5a5; direction: rtl; text-align: right;">
        <h3>⚠️ إرشادات السلامة الهندسية الحرجة لحماية القطع:</h3>
        <ol>
            <li><b>التأريض والتفريغ:</b> احرص دائماً على ارتداء سوار التأريض (ESD Wrist Strap) أو لمس سطح معدني مؤرض غير مطلي قبل التعامل مع اللوحات الإلكترونية الحساسة.</li>
            <li><b>فصل الطاقة بالكامل:</b> افصل كابل الكهرباء الرئيسي من المقبس الجداري وفرّغ الشحنات المتبقية في المكثفات قبل فتح صندوق الحاسوب.</li>
            <li><b>الأدوات المعزولة ومساحة العمل:</b> استخدم مفكات معزولة واعمل على بساط مضاد للكهرباء الساكنة؛ وتجنب السجاد أو الأقمشة التي تولّد شحنات كهربائية ساكنة.</li>
        </ol>
    </div>
    """, unsafe_allow_html=True)
