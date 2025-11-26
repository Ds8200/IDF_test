# IDF_test

## התקנה והרצה

### דרישות מערכת

- Python 3.9 או גרסה חדשה יותר
- pip (מנהל החבילות של Python)

### שלבי התקנה

#### 1. שכפול הפרויקט

```bash
git clone https://github.com/MichaelFriedman2025/IDF_test.git
cd IDF_test
```

#### 2. יצירת סביבה וירטואלית

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

#### 3. התקנת הספריות

```bash
pip install -r requirements.txt
```

או התקנה ידנית של הספריות העיקריות:
```bash
pip install fastapi uvicorn python-multipart
```

#### 4. הרצת התוכנית

**אופציה 1: הרצה ישירה**
```bash
python main.py
```

**אופציה 2: הרצה עם uvicorn**
```bash
uvicorn main:app --host 127.0.0.1 --port 8000 --reload
```

השרת יעלה על `http://127.0.0.1:8000`

### שימוש ב-API

#### 1. בדיקת חיבור

פתח בדפדפן או השתמש ב-curl:
```bash
curl http://127.0.0.1:8000/base
```

או פתח בדפדפן: `http://127.0.0.1:8000/base`

#### 2. העלאת קובץ CSV

**עם curl:**
```bash
curl -X POST "http://127.0.0.1:8000/csv/assignWithCsv" \
  -F "file=@path/to/your/file.csv"
```

**עם Python requests:**
```python
import requests

url = "http://127.0.0.1:8000/csv/assignWithCsv"
files = {"file": open("path/to/your/file.csv", "rb")}
response = requests.post(url, files=files)
print(response.json())
```

#### 3. תיעוד API (Swagger UI)

פתח בדפדפן: `http://127.0.0.1:8000/docs`

### מבנה קובץ CSV נדרש

קובץ ה-CSV צריך להכיל את העמודות הבאות (עם כותרות בעברית):
- מספר אישי
- שם פרטי
- שם משפחה
- מין
- עיר מגורים
- מרחק מהבסיס

**דוגמה:**
```csv
מספר אישי,שם פרטי,שם משפחה,מין,עיר מגורים,מרחק מהבסיס
123456789,יוחנן,כהן,זכר,תל אביב,50
987654321,שרה,לוי,נקבה,ירושלים,30
```

---
## ==================================================================================

## תיקוני באגים

### 1. תיקון שגיאת TypeError ב-`csv_handler.py`

**קובץ:** `csv_handler.py`  
**שורה:** 32  
**בעיה:** `TypeError: 'list' object cannot be interpreted as an integer`  
**תיקון:** שינוי `for bed in range(room):` ל-`for bed in range(len(room)):`

**פירוט:**
- המשתנה `room` הוא רשימה של מיטות, לא מספר שלם
- הפונקציה `range()` מצפה למספר שלם, לא לרשימה
- התיקון: שימוש ב-`len(room)` כדי לקבל את מספר המיטות בחדר

---

### 2. תיקון שגיאת AttributeError אפשרית ב-`csv_handler.py`

**קובץ:** `csv_handler.py`  
**שורה:** 33  
**בעיה:** גישה ל-`.id_number` על אובייקט `None` (מיטה ריקה)  
**תיקון:** הוספת בדיקה `if room[bed] is not None and room[bed].id_number == id_number:`

**פירוט:**
- מיטות ריקות מכילות `None`, לא אובייקט `Soldier`
- גישה ל-`.id_number` על `None` תגרום ל-`AttributeError`
- התיקון: בדיקה שהמיטה לא ריקה לפני גישה לתכונות

---

### 3. תיקון החזרת מיקום החייל ב-`csv_handler.py`

**קובץ:** `csv_handler.py`  
**שורות:** 28-35, 38-45  
**בעיה:** הפונקציה `get_location_of_soldier_bed` החזירה רק את שם הבניין ואת מספר המיטה, ללא מספר החדר  
**תיקון:** 
- שימוש ב-`enumerate()` כדי לקבל את אינדקס החדר
- החזרת tuple עם 3 ערכים: `(building_name, room_index, bed_index)`
- עדכון ההודעה ב-`get_assigning_soldiers_into_beds` לכלול גם את מספר החדר

**פירוט:**
- לפני התיקון: `result = (name, bed)` - רק שם הבניין ומיקום המיטה
- אחרי התיקון: `result = (name, room_index, bed)` - שם הבניין, מספר החדר ומיקום המיטה
- ההודעה עודכנה מ-`"at room {res[1]}"` ל-`"at room {res[1]} at bed {res[2]}"`

---

### 4. שמירת instance של ManagementBase לכל אורך חיי האפליקציה

**קובץ:** `app_state.py` (חדש), `main.py`, `routes/csv_route.py`  
**תיקון:** יצירת קובץ נפרד `app_state.py` לניהול ה-instance הגלובלי

**פירוט:**
- לפני התיקון: כל קריאה ל-`/csv/assignWithCsv` יצרה instance חדש של `ManagementBase`, מה שגרם לאיבוד הנתונים
- אחרי התיקון: instance אחד נשמר לכל אורך חיי האפליקציה, כך שהנתונים נשמרים בין קריאות שונות
- **תיקון נוסף:** פתרון בעיית circular import על ידי העברת ה-instance לקובץ נפרד `app_state.py`

**שינויים נוספים:**
- **`app_state.py` (חדש):** קובץ חדש המכיל את ה-instance הגלובלי של `ManagementBase`
- **`main.py` (שורה 4):** שינוי import ל-`app_state` במקום יצירת instance ישירות
- **`csv_route.py` (שורה 4, 13):** שינוי import ל-`app_state` והשימוש ב-`app_state.management_base_instance`
- **`csv_handler.py` (שורה 6, 10-18):** עדכון הפונקציה לקבל את ה-instance כפרמטר במקום ליצור חדש, והוספת ניקוי המיטות הקודמות לפני הקצאה חדשה

### 5. תיקון בעיית Circular Import

**קובץ:** `app_state.py` (חדש), `main.py`, `routes/csv_route.py`  
**בעיה:** `AttributeError: partially initialized module 'routes.csv_route' has no attribute 'router' (most likely due to a circular import)`  
**תיקון:** יצירת קובץ נפרד `app_state.py` לניהול ה-instance הגלובלי

**פירוט:**
- הבעיה: `csv_route.py` ייבא את `management_base_instance` מ-`main.py`, בעוד ש-`main.py` ייבא את `csv_route`, מה שיצר circular import
- הפתרון: העברת ה-instance לקובץ נפרד `app_state.py` שאינו תלוי באף אחד מהקבצים האחרים
- התוצאה: כל הקבצים יכולים לייבא את `app_state` ללא בעיות של circular import

---

## סיכום התיקונים

| קובץ | שורה | תיקון |
|------|------|-------|
| `csv_handler.py` | 32 | `range(room)` → `range(len(room))` |
| `csv_handler.py` | 33 | הוספת בדיקה `room[bed] is not None` |
| `csv_handler.py` | 31, 34 | שימוש ב-`enumerate()` להחזרת מספר החדר |
| `csv_handler.py` | 44 | עדכון ההודעה לכלול מספר חדר ומיטה |
| `csv_handler.py` | 6, 10-18 | עדכון לקבל `management_base` כפרמטר וניקוי מיטות לפני הקצאה |
| `app_state.py` | חדש | יצירת קובץ נפרד לניהול instance גלובלי (פתרון circular import) |
| `main.py` | 4 | שינוי import ל-`app_state` |
| `routes/csv_route.py` | 4, 13 | שינוי import ל-`app_state` והשימוש ב-`app_state.management_base_instance` |

---

## מבנה הנתונים

- **`buildings.buildings`**: Dictionary שבו המפתח הוא שם הבניין והערך הוא רשימה של חדרים
- **`building`**: רשימה של חדרים (כל building הוא list)
- **`room`**: רשימה של מיטות (כל room הוא list של Soldier objects או None)
- **`bed`**: אינדקס בחדר (0 עד len(room)-1)
