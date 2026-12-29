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

# تنسيق مخصص يدعم العربية مع منع التمدد الأفقي وشريط تنقل متجاوب على الموبايل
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

    a.header-anchor,
    [data-testid="stHeaderActionElements"],
    .stMarkdown a[href^="#"] {
        display: none !important;
        visibility: hidden !important;
    }

    /* شريط التنقل الأفقي المتجاوب (بديل st.tabs لتفادي القص والسهم الجانبي) */
    div[data-testid="stRadio"] > div[role="radiogroup"] {
        display: flex !important;
        flex-direction: row !important;
        flex-wrap: wrap !important;
        gap: 8px !important;
        direction: rtl !important;
        background-color: rgba(17, 24, 39, 0.92);
        padding: 10px !important;
        border-radius: 12px;
        border: 1px solid rgba(55, 65, 81, 0.6);
        width: 100% !important;
        box-sizing: border-box !important;
    }
    div[data-testid="stRadio"] label {
        background-color: #1f2937 !important;
        color: #d1d5db !important;
        padding: 8px 14px !important;
        border-radius: 8px !important;
        margin: 0 !important;
        cursor: pointer !important;
        border: 1px solid transparent !important;
        font-weight: 700 !important;
    }
    div[data-testid="stRadio"] label > div:first-child {
        display: none !important;
    }
    div[data-testid="stRadio"] label:has(input:checked) {
        background: linear-gradient(135deg, #3b82f6 0%, #1d4ed8 100%) !important;
        color: #ffffff !important;
        border-color: #60a5fa !important;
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

# شريط التنقل الرئيسي
sections = [
    "🚀 الرئيسية",
    "🛠️ تشخيص الأعطال",
    "💡 الملاحظات والاقتراحات",
    "⚡ السلامة الكهربائية (ESD)"
]
active_section = st.radio(
    "التنقل",
    sections,
    horizontal=True,
    label_visibility="collapsed"
)

# --- 1. الرئيسية ---
if active_section == sections[0]:
    st.markdown(
        '<h1 style="margin-bottom: 6px; font-size: clamp(1.5rem, 5vw, 2.5rem);">⚡ منصة بي سي تاك <span dir="ltr" style="unicode-bidi: isolate; white-space: nowrap;">(PC TechAssist)</span></h1>',
        unsafe_allow_html=True,
    )
    st.subheader("مساعد ذكي لتشخيص أعطال الحاسوب وتوجيه طلبة الصيانة خطوة بخطوة")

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
elif active_section == sections[1]:
    st.header("🛠️ محطة التشخيص الهندسي المتقدم للأعطال")
    st.write("اختر القطعة المستهدفة والعَرَض الظاهر للحصول على خطوات فحص ومعالجة فورية:")

    col1, col2 = st.columns(2)
    with col1:
        component = st.selectbox(
            "اختر القطعة العتادية أو القسم المستهدف:",
            [
                "الذاكرة العشوائية (RAM)",
                "المعالج (CPU) ومبرد الحرارة",
                "وحدة تزويد الطاقة (PSU)",
                "بطاقة الرسوميات (GPU)",
                "اللوحة الأم (Motherboard)",
                "وحدات التخزين (HDD / SSD)",
                "بطارية النظام وإعدادات (CMOS / BIOS)",
                "الأسلاك والوصلات الأمامية (Front Panel / Cables)",
                "تبريد الصندوق وتدفق الهواء (Case Fans & Airflow)",
                "المنافذ والملحقات (USB / Keyboard / Mouse)",
                "البرمجيات والتمهيد (Boot / OS / Drivers)"
            ]
        )
    with col2:
        symptom = st.selectbox(
            "المشكلة أو العَرَض الظاهر:",
            [
                "عدم الإقلاع أو سماع صفارات إنذار (POST Beeps)",
                "فقدان كامل للطاقة وعدم دوران المراوح",
                "ارتفاع مفاجئ في الحرارة وإيقاف تشغيل تلقائي",
                "شاشة سوداء أو رسالة (No Signal) مع دوران المراوح",
                "فشل نظام التشغيل في التعرف على وحدة التخزين",
                "إعادة تشغيل عشوائية ومتكررة للنظام",
                "ظهور شاشة الموت الزرقاء (BSOD) أو تعارض تعريفات",
                "زر التشغيل لا يستجيب (احتمال عكس أسلاك F_PANEL)",
                "تأخر الساعة والتاريخ أو فقدان إعدادات BIOS",
                "توقف الكيبورد/الماوس أو منافذ USB عن العمل"
            ]
        )

    if st.button("🚀 تشغيل التشخيص الهندسي الفوري"):
        if "RAM" in component:
            steps = (
                "1. <b>إخراج شرائح الذاكرة:</b> افصل الطاقة بالكامل وفك شرائح الرام (RAM) بحذر من منافذها.<br>"
                "2. <b>تنظيف الأسنان الذهبية:</b> نظّف نقاط التلامس الذهبية برفق باستخدام ممحاة ناعمة لإزالة الأكسدة.<br>"
                "3. <b>إعادة التثبيت:</b> أعد تركيب الشرائح في منافذ بديلة وتأكد من سماع صوت إحكام القفل."
            )
            beginner_tip = "خطأ تركيب غير محكم أو تفعيل إعدادات XMP/DOCP غير مستقرة — أعد التركيب واختبر بشريحة واحدة قبل الحكم بتلف الرام."
        elif "CPU" in component:
            steps = (
                "1. <b>توصيل مروحة المعالج:</b> تأكد من تثبيت كابل المروحة في منفذ <code>CPU_FAN</code> ودورانها بحرية.<br>"
                "2. <b>فحص المعجون الحراري:</b> افحص المعجون الحراري بين المعالج والمشتت؛ نظّفه وأعد وضعه إذا كان جافاً.<br>"
                "3. <b>تثبيت المشتت:</b> تأكد من توزيع الضغط بشكل متساوٍ على سطح المعالج."
            )
            beginner_tip = "غالباً جفاف المعجون الحراري أو نسيان توصيل كابل <code>CPU_FAN</code> أو إزالة الملصق البلاستيكي عن قاعدة المشتت."
        elif "PSU" in component:
            steps = (
                "1. <b>كابلات الطاقة الرئيسية:</b> افحص كابل الكهرباء وتأكد من إحكام توصيل كابل 24-pin ATX وكابل 8-pin EPS.<br>"
                "2. <b>أسلاك اللوحة الأمامية:</b> تحقق من توصيل أسلاك زر التشغيل في منافذ <code>F_PANEL</code> باللوحة الأم.<br>"
                "3. <b>مصدر الكهرباء:</b> اختبر المقبس الجداري ومنظم الجهد ومفتاح تشغيل مزود الطاقة الخلفي."
            )
            beginner_tip = "غالباً خطأ توصيل بسيط أو مفتاح الـ PSU على وضع (O) وليس (I) — افحص الكهرباء والأسلاك قبل تبديل المزود."
        elif "HDD" in component or "SSD" in component:
            steps = (
                "1. <b>كابلات البيانات والطاقة:</b> تأكد من إحكام توصيل كابلات SATA للبيانات والطاقة (أو تثبيت قرص M.2 NVMe).<br>"
                "2. <b>التعرف في BIOS:</b> ادخل إلى إعدادات BIOS/UEFI وتأكد من ظهور القرص وترتيب الإقلاع.<br>"
                "3. <b>فحص القطاعات التالفة:</b> استخدم أدوات فحص حالة القرص (S.M.A.R.T.) للتأكد من سلامته."
            )
            beginner_tip = "غالباً كابل SATA مفكوك جزئياً أو ترتيب الإقلاع (Boot Order) في BIOS غير مضبوط على قرص النظام."
        elif "CMOS" in component or "BIOS" in component:
            steps = (
                "1. <b>فحص جهد البطارية:</b> قِس جهد بطارية CR2032 بجهاز القياس (الملتيميتر)؛ يجب أن يكون قريباً من 3.0 فولت.<br>"
                "2. <b>إعادة ضبط BIOS:</b> أخرج البطارية لمدة دقيقتين أو استخدم جمبر <code>CLR_CMOS</code> لمسح الإعدادات الخاطئة.<br>"
                "3. <b>حفظ الإعدادات:</b> اضبط التاريخ والوقت وترتيب الإقلاع ثم احفظ الإعدادات قبل الخروج."
            )
            beginner_tip = "نفاد بطارية CR2032 أو إعداد BIOS خاطئ — استبدال البطارية رخيص ويحل مشكلة رجوع الإعدادات للافتراضي."
        elif "Front Panel" in component or "Cables" in component:
            steps = (
                "1. <b>مراجعة مخطط F_PANEL:</b> طابق أسلاك (<code>POWER SW</code>, <code>RESET SW</code>, <code>POWER LED</code>) مع دليل اللوحة الأم أو الكتابة المطبوعة بجانب السنون.<br>"
                "2. <b>كابل العرض:</b> تأكد من توصيل كابل الشاشة (HDMI/DP) في كرت الشاشة الخارجي إن وجد، وليس في منفذ اللوحة الأم بالخطأ.<br>"
                "3. <b>تبديل الكابل:</b> جرّب كابل HDMI/DP آخر للتأكد من عدم تلف الكابل نفسه."
            )
            beginner_tip = "أكثر خطأ شائع عند المبتدئين: خطأ توصيل أسلاك زر التشغيل أو تركيب كابل الشاشة بالمنفذ الخطأ — لا يوجد تلف قطعي هنا عادةً."
        elif "Case Fans" in component or "Airflow" in component:
            steps = (
                "1. <b>إزالة الغبار:</b> نظّف فلاتر الغبار وشفرات المراوح بهواء مضغوط مع تثبيت المروحة حتى لا تدور بسرعة عكسية.<br>"
                "2. <b>اتجاه تدفق الهواء:</b> تأكد من أن المراوح الأمامية تدخل الهواء البارد (Intake) والخلفية/العلوية تطرد الساخن (Exhaust).<br>"
                "3. <b>التأكد من التوصيل:</b> افحص كابلات المراوح في منافذ <code>SYS_FAN</code> أو الموزع (Hub)."
            )
            beginner_tip = "غالباً تراكم غبار أو اتجاه مروحة مقلوب يسبب احتباس الحرارة — التنظيف وتعديل الاتجاه يكفيان."
        elif "USB" in component or "Keyboard" in component:
            steps = (
                "1. <b>منافذ اللوحة الخلفية:</b> جرّب توصيل الكيبورد أو الماوس في منافذ USB الخلفية المتصلة مباشرة باللوحة الأم.<br>"
                "2. <b>كابل USB الداخلي:</b> إذا كانت المنافذ الأمامية لا تعمل، افحص كابل USB الداخلي الموصول باللوحة الأم.<br>"
                "3. <b>اختبار الملحق:</b> جرّب قطعة أخرى أو شغّل الجهاز بدون ملحقات إضافية لمعرفة إن كانت تسبب تعليق الإقلاع."
            )
            beginner_tip = "غالباً كابل USB الأمامي غير موصول أو عطل في الملحق نفسه وليس في اللوحة الأم."
        elif "Boot" in component or "Drivers" in component:
            steps = (
                "1. <b>الوضع الآمن (Safe Mode):</b> أدخل النظام إلى Safe Mode إذا ظهر BSOD أو تجمد بعد تحديث تعريف.<br>"
                "2. <b>ترتيب الإقلاع والتعريفات:</b> تأكد من اختيار القرص الصحيح في BIOS وأزل/أعد تثبيت تعريف كرت الشاشة أو الصوت المسبب للتعارض.<br>"
                "3. <b>فحص ملفات النظام:</b> استخدم أوامر الفحص الأساسية أو نقطة استعادة النظام (System Restore) قبل التفكير بالفرمتة."
            )
            beginner_tip = "غالباً مشكلة برمجية أو تعريف متعارض وليست تلفاً في العتاد — عالج الإعدادات قبل استبدال أي قطعة."
        else:
            steps = (
                "1. <b>الفحص البصري الكامل:</b> افحص كابلات الشاشة (HDMI/DP) وتأكد من تثبيت كارت الشاشة جيداً في منفذ PCIe.<br>"
                "2. <b>مراقبة الحرارة:</b> راقب درجات حرارة القطع تحت الضغط لاستبعاد الاختناق الحراري.<br>"
                "3. <b>فحص التماس الكهربائي:</b> تأكد من وجود قواعد التثبيت (Standoffs) بشكل صحيح أسفل اللوحة الأم لمنع أي قصر كهربائي."
            )
            beginner_tip = "تأكد أولاً من إحكام التوصيلات وعدم وجود قصر كهربائي قبل الشك بتلف اللوحة الأم أو كرت الشاشة."

        st.markdown(f"""
            <div style="background: rgba(16, 185, 129, 0.12); border: 1px solid #10b981; padding: 20px; border-radius: 12px; margin-top: 15px; direction: rtl; text-align: right;">
                <h3 style="color: #34d399; margin-top: 0;">✅ نتائج التشخيص الميداني لـ ({component} — العَرَض: {symptom}):</h3>
                <div>{steps}</div>
                <div style="margin-top: 14px; padding: 12px; border-radius: 8px; background: rgba(59, 130, 246, 0.14); border-right: 4px solid #60a5fa; color: #dbeafe;">
                    <strong>💡 الاحتمال الأرجح للمبتدئ:</strong> {beginner_tip}
                </div>
            </div>
        """, unsafe_allow_html=True)
        st.balloons()

# --- 3. الملاحظات والاقتراحات (Web3Forms) ---
elif active_section == sections[2]:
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
else:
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

