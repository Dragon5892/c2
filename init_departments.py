"""
ملف إعداد البيانات الأولية للأقسام
يحتوي على أقسام كلية العلوم المختلفة
"""
from models.user import db, Department
from flask import current_app

def init_departments():
    """إضافة الأقسام الأولية لقاعدة البيانات"""

    departments_data = [
        # الفرقة الأولى - الإعدادي
        {
            "name_ar": "إعدادي علوم",
            "name_en": "Science Preparatory",
            "code": "PREP_SCI",
            "grade": 1,
            "description": "السنة الإعدادية لكلية العلوم"
        },

        # الفرقة الثانية
        {
            "name_ar": "رياضيات",
            "name_en": "Mathematics",
            "code": "MATH",
            "grade": 2,
            "description": "قسم الرياضيات"
        },
        {
            "name_ar": "فيزياء",
            "name_en": "Physics", 
            "code": "PHYS",
            "grade": 2,
            "description": "قسم الفيزياء"
        },
        {
            "name_ar": "كيمياء",
            "name_en": "Chemistry",
            "code": "CHEM", 
            "grade": 2,
            "description": "قسم الكيمياء"
        },
        {
            "name_ar": "أحياء",
            "name_en": "Biology",
            "code": "BIO",
            "grade": 2, 
            "description": "قسم علوم الأحياء"
        },
        {
            "name_ar": "جيولوجيا",
            "name_en": "Geology",
            "code": "GEO",
            "grade": 2,
            "description": "قسم الجيولوجيا"
        },
        {
            "name_ar": "حاسب آلي",
            "name_en": "Computer Science", 
            "code": "CS",
            "grade": 2,
            "description": "قسم علوم الحاسب"
        },

        # الفرقة الثالثة - نفس الأقسام
        {
            "name_ar": "رياضيات",
            "name_en": "Mathematics",
            "code": "MATH_3",
            "grade": 3,
            "description": "قسم الرياضيات - الفرقة الثالثة"
        },
        {
            "name_ar": "فيزياء", 
            "name_en": "Physics",
            "code": "PHYS_3",
            "grade": 3,
            "description": "قسم الفيزياء - الفرقة الثالثة"
        },
        {
            "name_ar": "كيمياء",
            "name_en": "Chemistry",
            "code": "CHEM_3",
            "grade": 3,
            "description": "قسم الكيمياء - الفرقة الثالثة"
        },
        {
            "name_ar": "أحياء",
            "name_en": "Biology", 
            "code": "BIO_3",
            "grade": 3,
            "description": "قسم علوم الأحياء - الفرقة الثالثة"
        },
        {
            "name_ar": "جيولوجيا",
            "name_en": "Geology",
            "code": "GEO_3", 
            "grade": 3,
            "description": "قسم الجيولوجيا - الفرقة الثالثة"
        },
        {
            "name_ar": "حاسب آلي",
            "name_en": "Computer Science",
            "code": "CS_3",
            "grade": 3, 
            "description": "قسم علوم الحاسب - الفرقة الثالثة"
        },

        # الفرقة الرابعة - نفس الأقسام
        {
            "name_ar": "رياضيات",
            "name_en": "Mathematics", 
            "code": "MATH_4",
            "grade": 4,
            "description": "قسم الرياضيات - الفرقة الرابعة"
        },
        {
            "name_ar": "فيزياء",
            "name_en": "Physics",
            "code": "PHYS_4",
            "grade": 4,
            "description": "قسم الفيزياء - الفرقة الرابعة"
        },
        {
            "name_ar": "كيمياء", 
            "name_en": "Chemistry",
            "code": "CHEM_4",
            "grade": 4,
            "description": "قسم الكيمياء - الفرقة الرابعة"
        },
        {
            "name_ar": "أحياء",
            "name_en": "Biology",
            "code": "BIO_4", 
            "grade": 4,
            "description": "قسم علوم الأحياء - الفرقة الرابعة"
        },
        {
            "name_ar": "جيولوجيا",
            "name_en": "Geology",
            "code": "GEO_4",
            "grade": 4,
            "description": "قسم الجيولوجيا - الفرقة الرابعة"
        },
        {
            "name_ar": "حاسب آلي",
            "name_en": "Computer Science",
            "code": "CS_4",
            "grade": 4,
            "description": "قسم علوم الحاسب - الفرقة الرابعة"
        }
    ]

    try:
        # التحقق من وجود أقسام مسبقاً
        existing_departments = Department.query.count()
        if existing_departments > 0:
            print(f"يوجد {existing_departments} قسم في قاعدة البيانات")
            return

        # إضافة الأقسام
        for dept_data in departments_data:
            # التحقق من عدم وجود القسم مسبقاً
            existing = Department.query.filter_by(code=dept_data['code']).first()
            if not existing:
                department = Department(**dept_data)
                db.session.add(department)

        db.session.commit()
        print(f"✅ تم إضافة {len(departments_data)} قسم بنجاح")

    except Exception as e:
        db.session.rollback()
        print(f"❌ خطأ في إضافة الأقسام: {e}")
        raise e

def get_departments_by_grade(grade):
    """الحصول على أقسام فرقة محددة"""
    return Department.query.filter_by(grade=grade).all()

def get_all_departments():
    """الحصول على جميع الأقسام"""
    return Department.query.all()
