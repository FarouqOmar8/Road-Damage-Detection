# ابدأ من هنا - مشروع كشف أضرار الطرق

## فكرة المشروع
نستخدم YOLO لاكتشاف أضرار الطرق وتصنيفها إلى ثلاث فئات حسب الداتا المتوفرة:
- 0: Pothole (حفر)
- 1: Crack (شقوق)
- 2: Manhole (أغطية مناهل)

## الأدوات
- Google Colab لتشغيل الـ Notebooks والتدريب.
- Google Drive لحفظ Dataset والبيانات المجهزة وملفات الأوزان.
- GitHub لحفظ الكود والـ Notebooks والإعدادات والتوثيق.

## قبل التدريب
1. ارفع ملفات Train وValidation وTest إلى مجلد Google Drive المشترك، وافك ضغطها داخل جذر `RDD2022_Project`.
2. شارك المجلد مع حسابات أعضاء الفريق، واجعل كل عضو يضيف Shortcut إلى My Drive.
3. شغّل Notebook رقم 01 للتحقق من الصور والـ YOLO Labels وثبات تقسيم Train/Validation/Test.
4. استخدم `configs/data.yaml` كما هو، ولا تُعد تقسيم الصور عشوائيًا.
5. لا تطبق Data Augmentation على Validation أو Test.

## ملفات العمل
| الملف | المسؤول |
|---|---|
| `01_dataset_preparation.ipynb` | سوار |
| `02_augmentation_study.ipynb` | باكر |
| `03_yolo_training.ipynb` | فاروق |
| `04_model_evaluation.ipynb` | محمد |

## طريقة العمل على GitHub
كل عضو يعمل على Branch خاص به، ولا يعدّل Notebook عضو آخر دون تنسيق. بعد إنهاء المهمة يرفع التعديلات ويفتح Pull Request إلى `main`.

أسماء الفروع:
- `feature/data-preparation`
- `feature/augmentation-study`
- `feature/yolo-training`
- `feature/model-evaluation`

## قواعد مهمة
- لا ترفعوا Dataset كاملة إلى GitHub.
- لا ترفعوا ملفات أوزان كبيرة مثل `best.pt`.
- لا ترفعوا مفاتيح Kaggle أو كلمات المرور.
- خزّنوا البيانات والأوزان الكبيرة في Google Drive المشترك.
- لا تطبقوا Data Augmentation على Validation أو Test.
- لا تفترضوا أن Annotations بصيغة YOLO قبل فحصها.

## أول خطوة
افتحوا Notebook رقم 01، وافحصوا المجلدات والـ annotations، ثم وثّقوا ما وجدتموه. لا تخترعوا أعداد صور أو نتائج؛ اكتبوها بعد الفحص الفعلي.
