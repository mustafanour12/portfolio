import json

from django.core.exceptions import ValidationError
from django.core.validators import validate_email
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_POST

from .models import ContactMessage

PROFILE = {
    "name": "Mostafa Nour Eldin Abdel Wasea",
    "role": "Web Developer",
    "tagline": "Python • Django • HTML • CSS • JavaScript",
    "bio": (
        "مطور ويب مهتم ببناء تطبيقات ويب سريعة ومنظمة باستخدام Python و Django "
        "مع واجهات مستخدم نظيفة ومتجاوبة."
    ),
    "email": "mo.nour123406@gmail.com",
    "location": "مصر",
    "avatar_static_path": "portfolio/images/avatar.jpg",
}

SKILL_GROUPS = [
    {
        "category": "Backend",
        "items": ["Python", "Django", "SQLite / SQL", "REST APIs"],
    },
    {
        "category": "Frontend",
        "items": ["HTML5", "CSS3", "JavaScript", "Responsive Design"],
    },
    {
        "category": "Tools",
        "items": ["Git & GitHub", "VS Code", "Django Admin"],
    },
]

PROJECTS = [
    {
        "title": "Personal Portfolio & Contact Hub",
        "description": "موقع بورتفوليو شخصي متكامل بـ Django مع حفظ رسائل الزوار في قاعدة البيانات ودعم الوضع الليلي والنهاري.",
        "tags": ["Django", "HTML/CSS", "JavaScript", "SQLite"],
        "url": "#contact",
        "cta": "تواصل بخصوص المشروع",
    },
    {
        "title": "Web App Backend Architecture",
        "description": "تصميم أنظمة خلفية نظيفة مع نماذج بيانات واضحة، تحقق من المدخلات، ولوحة تحكم مخصصة في Django.",
        "tags": ["Python", "Django ORM", "Admin"],
        "url": "#contact",
        "cta": "اطلب تفاصيل",
    },
    {
        "title": "Responsive UI Components",
        "description": "بناء واجهات عربية (RTL) متجاوبة وسريعة التحميل لجميع الشاشات مع تجربة مستخدم مريحة.",
        "tags": ["HTML5", "CSS3", "RTL", "JS"],
        "url": "#contact",
        "cta": "تواصل معي",
    },
]


def home(request):
    """Render the main portfolio page."""
    context = {
        "profile": PROFILE,
        "skill_groups": SKILL_GROUPS,
        "projects": PROJECTS,
    }
    return render(request, "portfolio/index.html", context)


@require_POST
def send_message(request):
    """Validate and store an AJAX contact form submission."""
    try:
        payload = json.loads(request.body.decode("utf-8"))
    except (json.JSONDecodeError, UnicodeDecodeError):
        return JsonResponse({"ok": False, "error": "بيانات غير صالحة."}, status=400)

    name = str(payload.get("name", "")).strip()
    email = str(payload.get("email", "")).strip()
    subject = str(payload.get("subject", "")).strip()
    message = str(payload.get("message", "")).strip()

    if not name or not email or not message:
        return JsonResponse(
            {"ok": False, "error": "من فضلك املأ الاسم والإيميل والرسالة."},
            status=400,
        )

    try:
        validate_email(email)
    except ValidationError:
        return JsonResponse(
            {"ok": False, "error": "صيغة الإيميل غير صحيحة."},
            status=400,
        )

    ContactMessage.objects.create(
        sender_name=name,
        sender_email=email,
        subject=subject,
        message=message,
    )
    return JsonResponse({"ok": True, "message": "تم إرسال رسالتك بنجاح! سأتواصل معك قريباً."})
