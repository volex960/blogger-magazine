# -*- coding: utf-8 -*-
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAME, SUB = "مِرآة", "MIRAT"
NAV = [("index.html", "الرئيسية"), ("category.html", "تقنية"), ("category.html", "ثقافة"),
       ("category.html", "اقتصاد"), ("author.html", "من نحن"), ("contact.html", "تواصل")]
AR = str.maketrans("0123456789", "٠١٢٣٤٥٦٧٨٩")

LEAD = ("كيف يعيد الذكاء الاصطناعي تشكيل سوق العمل المصري؟",
        "من شركات البرمجة في القاهرة الجديدة إلى مراكز الاتصال في الإسكندرية، تغيّر أدوات العمل أسرع من قدرة اللوائح على اللحاق بها.",
        "تحليل", "هدى الشامي", "١٢ دقيقة قراءة")
MINIS = [
    ("الثقافة", "المهرجان الذي أعاد الحياة إلى وسط البلد: خمس ليالٍ في شارع شريف", "قبل ٣ ساعات"),
    ("الاقتصاد", "الجنيه والتضخم: ماذا يعني تثبيت الفائدة للمشتري الصغير؟", "قبل ٥ ساعات"),
    ("تقنية", "شركات ناشئة بلا مكاتب: تجربة ثلاث فرق تعمل بالكامل عن بُعد", "قبل ٨ ساعات"),
]
CARDS = [
    ("تقنية", "منصة مصرية تفتح بياناتها للمطورين: ما الذي يعنيه ذلك فعلًا؟", "كيف تحوّلت واجهة برمجية واحدة إلى ٤٠ تطبيقًا صغيرًا في ستة أشهر.", "هدى الشامي", "٧ دقائق"),
    ("ثقافة", "الترجمة في زمن الآلة: هل يبقى للنص العربي مترجم بشري؟", "ثلاثة مترجمين يتحدثون عن القواعد والسرعة والسعر الذي يدفعه القارئ.", "عمر عبد الله", "٩ دقائق"),
    ("اقتصاد", "المتاجر الصغيرة والتوصيل: حساب الربح بعد العمولة", "قراءة في أرقام ٢٠ متجرًا: من يدفع ثمن الشحن السريع؟", "منى فتحي", "٦ دقائق"),
    ("تقنية", "مراكز البيانات في الصحراء: لماذا تتنافس الشركات على الأرض والمياه؟", "الأرض رخيصة، والكهرباء أرخص، لكن الماء هو الشرط الخفي.", "كريم سعيد", "١١ دقيقة"),
    ("ثقافة", "المسرح المستقل يعود: كيف تُموَّل العروض بلا دعم رسمي؟", "خمس فرق تحكي عن التذاكر والجهات الراعية والجمهور الجديد.", "سلمى راشد", "٨ دقائق"),
    ("اقتصاد", "التعليم الخاص والأسعار: ماذا تقول قوائم المصروفات؟", "مقارنة بين ١٥ مدرسة في ثلاث محافظات.", "أحمد نصر", "٥ دقائق"),
]
POSTS = [
    ("تقنية", "دليل عملي: كيف تحمي بياناتك على الهاتف في عشر دقائق؟", "خطوات بسيطة تغطي النسخ الاحتياطي والصلاحيات وكلمات المرور.", "هدى الشامي", "قبل ٤ ساعات"),
    ("اقتصاد", "السياحة الشتوية: أرقام الأقصر وأسوان هذا الموسم", "إشغال الفنادق، أسعار الطيران، وما يقوله أصحاب البازارات.", "منى فتحي", "أمس"),
    ("ثقافة", "سبعة كتب عربية تستحق القراءة هذا الشهر", "اختيارات المحررين من الإصدارات الجديدة، بلا مجاملات.", "سلمى راشد", "أمس"),
    ("تقنية", "لماذا تعيد الشركات الكبرى فتح مكاتبها في القاهرة؟", "الأجور والتوقيت والكوادر: ثلاثة أسباب متكررة في كل إعلان وظيفة.", "كريم سعيد", "قبل يومين"),
]
GRADS = ["linear-gradient(150deg,#4a3b3b,#241c1c)", "linear-gradient(150deg,#2f4257,#182430)",
         "linear-gradient(150deg,#4b4230,#262115)", "linear-gradient(150deg,#3a3f52,#1d2029)",
         "linear-gradient(150deg,#52323a,#2a1a1e)", "linear-gradient(150deg,#2f4a45,#172724)"]
RANK = ["لماذا رفع الدعم عن الخبز غيّر حسابات الأسر؟", "خمس أدوات مجانية تنافس البرامج المدفوعة",
        "الطريق إلى العلمين: ما بعد الموسم", "شركات التوصيل تخفض العمولة: قراءة في الأرقام",
        "مدارس اللغات والمناهج الجديدة: تجربة أول فصل"]


def head(title, desc, active="index.html"):
    nav = "".join('<a href="%s"%s>%s</a>' % (h, ' class="is-on"' if t == active else "", t) for h, t in NAV)
    return """<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s — مجلة %s</title>
<meta name="description" content="%s">
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="assets/css/style.css">
</head>
<body>
<div class="ticker"><div class="wrap ticker__in"><b>عاجل</b>
  <span>مجلس الوزراء يقرّ حزمة حوافز للشركات الناشئة · البورصة تغلق مرتفعة ١٫٨٪ · افتتاح معرض الكتاب الدولي الأسبوع القادم</span></div></div>
<header class="top"><div class="wrap top__in">
  <a href="index.html" class="logo">%s<small>%s</small></a>
  <nav class="nav" id="nav">%s</nav>
  <div class="icons">
    <button class="icon" aria-label="بحث"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/></svg></button>
    <button class="icon" aria-label="حساب"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 3.6-6 8-6s8 2 8 6"/></svg></button>
    <button class="burger" id="burger" aria-label="القائمة"><span></span></button>
  </div>
</div></header>
""" % (title, NAME, desc, NAME, SUB, nav)


FOOT = """
<footer class="foot"><div class="wrap">
  <div class="foot__grid">
    <div>
      <div class="logo">%s<small>%s</small></div>
      <p style="font-size:13.5px;max-width:36ch">مجلة عربية مستقلة: تحليلات ومقالات عن التقنية والثقافة والاقتصاد، بلا ضجيج.</p>
    </div>
    <div><h5>الأقسام</h5><a href="category.html">تقنية</a><a href="category.html">ثقافة</a><a href="category.html">اقتصاد</a></div>
    <div><h5>المجلة</h5><a href="author.html">من نحن</a><a href="contact.html">تواصل</a><a href="author.html">سياسة التحرير</a></div>
    <div><h5>تابعنا</h5><a href="#">النشرة البريدية</a><a href="#">RSS</a><a href="#">أرشيف الأعداد</a></div>
  </div>
  <div class="foot__bottom"><span>© ٢٠٢٦ مجلة %s — نسخة تجريبية للقالب. الأسماء والمقالات وهمية.</span><span>قالب من VIZORA · ترخيص تجاري</span></div>
</div></footer>
<script src="assets/js/main.js"></script>
</body></html>
""" % (NAME, SUB, NAME)


def page_index():
    minis = "".join("""<a class="mini" href="article.html"><div class="mini__img" style="background:%s"></div>
      <div><div class="mini__cat">%s</div><h3>%s</h3><time>%s</time></div></a>""" % (GRADS[i % 6], m[0], m[1], m[2]) for i, m in enumerate(MINIS))
    cards = "".join("""<a class="card reveal" href="article.html"><div class="card__img" style="background:%s"><span>%s</span></div>
      <div class="card__body"><h3>%s</h3><p>%s</p>
      <div class="card__meta"><span>%s</span><span>·</span><span>%s</span></div></div></a>""" % (GRADS[i % 6], c[0], c[1], c[2], c[3], c[4]) for i, c in enumerate(CARDS))
    posts = "".join("""<a class="post reveal" href="article.html"><div class="post__img" style="background:%s"></div>
      <div><div class="mini__cat">%s</div><h3>%s</h3><p>%s</p>
      <div class="card__meta" style="margin-top:6px"><span>%s</span><span>·</span><span>%s</span></div></div></a>"""
                    % (GRADS[i % 6], p[0], p[1], p[2], p[3], p[4]) for i, p in enumerate(POSTS))
    rank = "".join('<a href="article.html">%s</a>' % r for r in RANK)
    tags = "".join('<a href="category.html">%s</a>' % t for t in ["تقنية", "ثقافة", "اقتصاد", "تعليم", "صحة", "سياحة", "كتب", "ريادة"])
    return head("الرئيسية", "مجلة عربية مستقلة: تحليلات ومقالات عن التقنية والثقافة والاقتصاد.") + """
<main class="wrap">
  <section class="hero">
    <a class="lead reveal" href="article.html">
      <div class="lead__body">
        <span class="kicker">%s</span>
        <h1>%s</h1>
        <p>%s</p>
        <div class="byline"><span class="av">ه</span><span>%s</span><span>·</span><span>%s</span><span>·</span><span>٢ ديسمبر ٢٠٢٦</span></div>
      </div>
    </a>
    <div class="stack">%s</div>
  </section>

  <section class="sec">
    <div class="sec__head"><h2>مختارات المحررين</h2><span class="line"></span><a href="category.html">كل المقالات ←</a></div>
    <div class="cards">%s</div>
  </section>

  <div class="split">
    <div>
      <div class="sec__head"><h2>أحدث المقالات</h2><span class="line"></span><a href="category.html">الأرشيف ←</a></div>
      %s
    </div>
    <aside class="side">
      <div class="widget news">
        <h4>النشرة الأسبوعية</h4>
        <p>أفضل ما نشرناه كل خميس، في رسالة واحدة. بلا إعلانات.</p>
        <form onsubmit="return false"><input type="email" placeholder="بريدك الإلكتروني" aria-label="البريد"><button>اشترك مجانًا</button></form>
      </div>
      <div class="widget"><h4>الأكثر قراءة</h4><div class="rank">%s</div></div>
      <div class="widget"><h4>الوسوم</h4><div class="tags">%s</div></div>
      <div class="widget"><h4>عن المجلة</h4><p style="font-size:13.5px;color:var(--muted)">ننشر تحليلات طويلة ومقالات قصيرة عن التقنية والثقافة والاقتصاد في العالم العربي، بتحرير بشري ومراجعة حقائق قبل النشر.</p><a href="author.html" style="font-size:13px;font-weight:800;color:var(--red);display:inline-block;margin-top:8px">تعرّف على الفريق ←</a></div>
    </aside>
  </div>
</main>
""" % (LEAD[2], LEAD[0], LEAD[1], LEAD[3], LEAD[4], minis, cards, posts, rank, tags) + FOOT


def page_article():
    return head("كيف يعيد الذكاء الاصطناعي تشكيل سوق العمل المصري؟", "تحليل: أثر أدوات الذكاء الاصطناعي على الوظائف والمهارات في مصر.", "index.html") + """
<main class="wrap art">
  <article>
    <div class="art__head">
      <span class="kicker">تحليل</span>
      <h1>كيف يعيد الذكاء الاصطناعي تشكيل سوق العمل المصري؟</h1>
      <p class="art__lead">من شركات البرمجة في القاهرة الجديدة إلى مراكز الاتصال في الإسكندرية، تغيّر أدوات العمل أسرع من قدرة اللوائح على اللحاق بها. تحدثنا إلى ١٤ موظفًا ومديرًا في خمس قطاعات.</p>
      <div class="byline" style="color:var(--muted);margin-top:14px"><span class="av" style="background:var(--ink)">ه</span><span>هدى الشامي</span><span>·</span><span>٢ ديسمبر ٢٠٢٦</span><span>·</span><span>١٢ دقيقة قراءة</span></div>
    </div>
    <div class="art__img"></div>
    <p>في مكتب صغير بمنطقة القاهرة الجديدة، يعمل فريق من سبعة أشخاص على منتج برمجي كان يحتاج قبل ثلاث سنوات إلى أربعة عشر. الفارق ليس في ساعات العمل، بل في المهام التي انتقلت إلى أدوات توليد ومراجعة آلية: كتابة الاختبارات، توثيق الواجهات، وتحويل التصاميم إلى صفحات.</p>
    <p>هذا التحول لا يعني اختفاء الوظائف بالضرورة، لكنه يعيد ترتيب المهارات المطلوبة. المبرمج الذي يجيد قراءة المتطلبات واختبار النتائج أصبح أكثر قيمة من الذي يجيد كتابة الكود المتكرر بسرعة.</p>
    <h2>ثلاثة تحولات واضحة</h2>
    <p>الأول في مراكز الاتصال: أدوات الرد الآلي قلّصت الحاجة إلى الصف الأول من الدعم، ونقلت الطلب إلى موظفين يعالجون الحالات المعقدة. الثاني في الترجمة والتحرير: السرعة تضاعفت، لكن السعر لكل كلمة انخفض، فانتقل الفرق إلى التحرير والمراجعة. الثالث في المحاسبة والمراجعة، حيث أصبحت المهمة الأساسية هي اكتشاف الخطأ لا إدخال البيانات.</p>
    <blockquote>«المشكلة ليست أن الأداة تكتب أفضل مني، بل أن العميل صار يتوقع التسليم في نصف الوقت بنفس السعر.» — مدير فريق في شركة برمجيات بالقاهرة</blockquote>
    <p>الأرقام الرسمية لا تلتقط هذا التغيير بعد. مسوحات التوظيف تقيس عدد الوظائف لا مضمونها، والفرق الحقيقي يظهر في إعلانات الوظائف: طلبات أقل لـ«إدخال بيانات»، وأكثر لـ«مراجعة مخرجات» و«تصميم عمليات».</p>
    <h2>ما الذي يمكن فعله؟</h2>
    <p>الشركات الصغيرة هي الأكثر تعرضًا: لا تملك فريق تدريب، ولا ميزانية لإعادة التأهيل، وتعتمد على سرعة التنفيذ. في المقابل، هي الأسرع في التبني لأن قرارها لا يمر بثلاث لجان.</p>
    <p>للموظف، الفارق الحقيقي في الأشهر القادمة سيكون في القدرة على توثيق ما يفعله: أي مهمة تأخذ وقته، وأي جزء منها يمكن أن يصبح آليًا، وأي جزء يحتاج حكمًا بشريًا لا يُستبدل.</p>
    <div class="share"><span>شارك المقال:</span><a href="#">X</a><a href="#">f</a><a href="#">in</a><a href="#">↗</a></div>
    <div class="author"><span class="av">ه</span><div><b>هدى الشامي</b><p>محررة تقنية، تغطي سوق العمل والشركات الناشئة منذ ٢٠١٧.</p></div></div>
  </article>
  <aside class="side">
    <div class="widget news"><h4>النشرة الأسبوعية</h4><p>أفضل ما نشرناه كل خميس في رسالة واحدة.</p>
      <form onsubmit="return false"><input type="email" placeholder="بريدك الإلكتروني" aria-label="البريد"><button>اشترك مجانًا</button></form></div>
    <div class="widget"><h4>مقالات ذات صلة</h4><div class="rank">
      <a href="article.html">مراكز البيانات في الصحراء: الأرض والمياه</a>
      <a href="article.html">شركات ناشئة بلا مكاتب: ثلاث تجارب</a>
      <a href="article.html">دليل عملي: حماية بياناتك في عشر دقائق</a>
      <a href="article.html">لماذا تعيد الشركات فتح مكاتبها؟</a>
    </div></div>
    <div class="widget"><h4>الوسوم</h4><div class="tags"><a href="category.html">تقنية</a><a href="category.html">سوق العمل</a><a href="category.html">مصر</a><a href="category.html">تحليل</a></div></div>
  </aside>
</main>
""" + FOOT


def page_category():
    cards = "".join("""<a class="card reveal" href="article.html"><div class="card__img" style="background:%s"><span>%s</span></div>
      <div class="card__body"><h3>%s</h3><p>%s</p>
      <div class="card__meta"><span>%s</span><span>·</span><span>%s</span></div></div></a>""" % (GRADS[i % 6], c[0], c[1], c[2], c[3], c[4]) for i, c in enumerate(CARDS))
    return head("تقنية", "كل مقالات قسم التقنية في مجلة مِرآة.", "تقنية") + """
<main class="wrap">
  <div class="cathead">
    <div><h1>تقنية</h1><p>تحليلات ومقالات عن الشركات الناشئة والبنية التحتية وسوق العمل الرقمي.</p></div>
    <span class="pill">٢٤ مقالًا</span>
  </div>
  <section class="sec"><div class="cards">%s</div></section>
  <p style="margin-top:26px;font-size:13.5px;color:var(--muted)">الصفحة ١ من ٤ · <a href="#" style="color:var(--red);font-weight:800">الصفحة التالية ←</a></p>
</main>
""" % cards + FOOT


def page_author():
    return head("من نحن", "فريق تحرير مجلة مِرآة وسياسة النشر.", "author.html") + """
<main class="wrap">
  <div class="cathead"><div><h1>من نحن</h1><p>مجلة عربية مستقلة، تأسست ٢٠٢٤، تنشر تحليلات ومقالات عن التقنية والثقافة والاقتصاد.</p></div>
    <span class="pill">٧ محررين</span></div>
  <section class="sec"><div class="sec__head"><h2>فريق التحرير</h2><span class="line"></span></div>
    <div class="cards">
      <div class="card"><div class="card__body"><h3>هدى الشامي</h3><p>رئيسة التحرير — تقنية وسوق العمل.</p><div class="card__meta"><span>٤٨ مقالًا</span></div></div></div>
      <div class="card"><div class="card__body"><h3>عمر عبد الله</h3><p>محرر ثقافة — كتب ومسرح وترجمة.</p><div class="card__meta"><span>٣١ مقالًا</span></div></div></div>
      <div class="card"><div class="card__body"><h3>منى فتحي</h3><p>محررة اقتصاد — أسعار وأسواق وتعليم.</p><div class="card__meta"><span>٢٧ مقالًا</span></div></div></div>
    </div>
  </section>
  <section class="sec"><div class="sec__head"><h2>سياسة النشر</h2><span class="line"></span></div>
    <div class="widget" style="border:0;padding:0">
      <p style="font-size:15px;color:#2a2d34">ننشر ما نستطيع الدفاع عنه: كل رقم في مقال منشور له مصدر، وكل اقتباس مرّ على صاحبه. المقالات المدفوعة تُوسم بوضوح، ولا نقبل محتوى مقابل مبلغ دون ذكر ذلك. نصحح الأخطاء في مكانها مع تاريخ التصحيح.</p>
    </div>
  </section>
</main>
""" + FOOT


def page_contact():
    return head("تواصل", "تواصل مع فريق تحرير مجلة مِرآة: اقتراح موضوع، تصحيح، أو إعلان.", "contact.html") + """
<main class="wrap">
  <div class="cathead"><div><h1>تواصل معنا</h1><p>اقتراح موضوع، تصحيح معلومة، أو استفسار عن الإعلان في المجلة.</p></div></div>
  <div class="split">
    <div class="widget" style="padding:24px">
      <h4>أرسل رسالة</h4>
      <div class="ok-msg" id="ok" style="display:none;background:#eaf6ef;border:1px solid #bfe0cd;color:#1c8a5b;padding:12px;border-radius:8px;margin-bottom:14px;font-weight:700">وصلتنا رسالتك، وسنرد خلال يومي عمل.</div>
      <div style="background:#fdf3e2;border:1px solid #f0dcb8;color:#7a5a17;padding:12px;border-radius:8px;font-size:13px;margin-bottom:14px">نسخة ديمو: النموذج يتحقق من البيانات ويعرض رسالة نجاح ولا يرسل بريدًا.</div>
      <form id="contactForm" novalidate>
        <div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-bottom:12px">
          <input required placeholder="الاسم" style="border:1px solid var(--line);border-radius:6px;padding:10px 12px">
          <input required type="email" placeholder="البريد" style="border:1px solid var(--line);border-radius:6px;padding:10px 12px">
        </div>
        <textarea required placeholder="رسالتك…" style="width:100%;min-height:150px;border:1px solid var(--line);border-radius:6px;padding:10px 12px;margin-bottom:12px"></textarea>
        <button style="background:var(--red);color:#fff;border-radius:6px;padding:11px 20px;font-weight:800">أرسل</button>
      </form>
    </div>
    <aside class="side">
      <div class="widget"><h4>البريد</h4><p style="font-size:14px">editor@mirat.eg</p></div>
      <div class="widget"><h4>الإعلان</h4><p style="font-size:14px">ads@mirat.eg</p></div>
      <div class="widget"><h4>العنوان</h4><p style="font-size:14px">١٢ شارع شريف، وسط البلد، القاهرة</p></div>
    </aside>
  </div>
</main>
""" + FOOT


PAGES = {"index.html": page_index, "article.html": page_article, "category.html": page_category,
         "author.html": page_author, "contact.html": page_contact}
for fn, f in PAGES.items():
    open(os.path.join(ROOT, fn), "w", encoding="utf-8").write(f())
    print("wrote", fn)
