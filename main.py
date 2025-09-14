import os
import sys
from flask import Flask, send_from_directory, jsonify
from flask_cors import CORS
from flask_migrate import Migrate
from models.user import db
from routes.user import user_bp
from routes.chatbot import chatbot_bp  
from routes.admin import admin_bp

app = Flask(__name__, static_folder=os.path.join(os.path.dirname(__file__), 'static'))
app.config['SECRET_KEY'] = 'asdf#FGSgvasgf$5$WGT'

# إعداد CORS للسماح بالطلبات من أي مصدر
CORS(app)

# تسجيل المسارات
app.register_blueprint(user_bp, url_prefix='/api')
app.register_blueprint(chatbot_bp, url_prefix='/api')
app.register_blueprint(admin_bp, url_prefix='/api/admin')

# إعداد قاعدة البيانات
app.config['SQLALCHEMY_DATABASE_URI'] = f"sqlite:///{os.path.join(os.path.dirname(__file__), 'database', 'app.db')}"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# إنشاء مجلد قاعدة البيانات
os.makedirs(os.path.join(os.path.dirname(__file__), 'database'), exist_ok=True)

# تهيئة قاعدة البيانات و Migrate
db.init_app(app)
migrate = Migrate(app, db)

# إنشاء الجداول وإضافة البيانات الأولية
def init_database():
    """إنشاء الجداول وإضافة البيانات الأولية"""
    try:
        db.create_all()
        print("✅ تم إنشاء جداول قاعدة البيانات بنجاح")

        # إضافة البيانات الأولية للأقسام
        from init_departments import init_departments
        init_departments()

    except Exception as e:
        print(f"⚠️ خطأ في إعداد قاعدة البيانات: {e}")
        import traceback
        traceback.print_exc()

with app.app_context():
    init_database()

@app.route('/', defaults={'path': ''})
@app.route('/<path:path>')
def serve(path):
    static_folder_path = app.static_folder
    if static_folder_path is None:
        return "Static folder not configured", 404

    if path != "" and os.path.exists(os.path.join(static_folder_path, path)):
        return send_from_directory(static_folder_path, path)
    else:
        index_path = os.path.join(static_folder_path, 'index.html')
        if os.path.exists(index_path):
            return send_from_directory(static_folder_path, 'index.html')
        else:
            return "index.html not found", 404

@app.errorhandler(413)
def too_large(e):
    return jsonify({'error': 'الملف كبير جداً. الحد الأقصى 16 ميجابايت'}), 413

@app.errorhandler(500)
def internal_error(e):
    return jsonify({'error': 'حدث خطأ داخلي في الخادم'}), 500

# معلومات التطبيق والإصدار
@app.route('/api/info')
def app_info():
    return jsonify({
        'name': 'كلية العلوم - بوت الدردشة المحسن v3.0',
        'version': '3.0.0',
        'features': {
            'enhanced_file_processing': True,
            'chat_logging': True,
            'user_sessions': True,
            'full_pdf_reading': True,
            'intelligent_chunking': True,
            'department_management': True,
            'multi_department_files': True,
            'auto_departments_init': True
        },
        'last_updated': '2024-09-14',
        'improvements': [
            'حل مشكلة تحميل الأقسام على Replit',
            'إضافة بيانات أولية للأقسام تلقائياً',
            'تحسين واجهة إدارة الأقسام',
            'دعم رفع ملف واحد لأكثر من قسم',
            'معالجة أفضل للأخطاء'
        ]
    })

@app.route('/api/health')
def health_check():
    """فحص صحة التطبيق"""
    try:
        from models.user import Department
        dept_count = Department.query.count()
        return jsonify({
            'status': 'healthy',
            'database': 'connected',
            'departments_count': dept_count
        })
    except Exception as e:
        return jsonify({
            'status': 'error',
            'error': str(e)
        }), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
